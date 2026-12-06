"""Installed map units in stable order. No active-map selection is used for reading."""
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass
import json
import math
import sqlite3
import threading
from pathlib import Path

from engine.map_geometry import Geometry
from engine.paths import ro_uri
from engine.setup import geometry_pair, install


TILE_FEATURES = ('SELECT f.id,f.layer,f.cls,f.name,f.minz,f.geom FROM feat_idx i JOIN feat f ON f.id=i.id '
                 'WHERE i.maxx>=? AND i.minx<=? AND i.maxy>=? AND i.miny<=? AND i.minz<=? ORDER BY f.id')
PLACE_IMPORTANCE = ("SELECT MIN(CASE f.cls WHEN 'city' THEN 0 WHEN 'town' THEN 1 ELSE 2 END) "
                    'FROM feat_idx i JOIN feat f ON f.id=i.id WHERE i.minx BETWEEN ? AND ? '
                    "AND i.miny BETWEEN ? AND ? AND i.minz<=10 AND f.layer='place' AND f.name=?")


@dataclass(frozen=True)
class MapSet:
    name: str
    unit: Path

    @property
    def geo(self):
        return self.unit / 'derived/geo'

    @property
    def atlas(self):
        return self.unit / 'library-data/geography/resources/atlas.sqlite'


_tls = threading.local()
_gate = threading.RLock()  # protects only the set registry, never SQLite execution
_generations = {}
_sets = {}
_libraries = {}


class _Set:
    def __init__(self):
        self.condition = threading.Condition()
        self.readers = 0
        self.writer = False
        self.generation = 0
        self.handles = set()  # removal owns every cached handle, even after thread exit
        self.handles_lock = threading.RLock()
        self.local = threading.local()

    @contextmanager
    def reading(self):
        # Nested SQL overlap checks already own a read lease. A waiting remover
        # must not prevent that reader from completing its nested query.
        depth = getattr(self.local, 'depth', 0)
        with self.condition:
            while self.writer and not depth:
                self.condition.wait()
            self.readers += 1
            self.local.depth = depth + 1
        try:
            yield
        finally:
            with self.condition:
                self.local.depth -= 1
                self.readers -= 1
                self.condition.notify_all()

    @contextmanager
    def releasing(self, retire=False):
        with self.condition:
            while self.writer:
                self.condition.wait()
            self.writer = True
            while self.readers:
                self.condition.wait()
            self.generation += 1
            with self.handles_lock:
                handles = list(self.handles)
            for handle in handles:
                handle.close(retire=retire)
        try:
            yield
        finally:
            with self.condition:
                self.writer = False
                self.condition.notify_all()


def _unit(lib, path):
    units = lib / 'derived/geo/maps'
    if path.is_relative_to(units):
        return units / path.relative_to(units).parts[0]
    return lib


def _set(lib, path):
    key = (lib, _unit(lib, path))
    with _gate:
        if key not in _sets:
            _sets[key] = _Set()
        return _sets[key]


def _library(lib):
    with _gate:
        if lib not in _libraries:
            _libraries[lib] = _Set()
        return _libraries[lib]


class _Rows:
    """Detached query results cannot retain a file lock during live removal."""
    def __init__(self, rows):
        self.rows = iter(rows)

    def __iter__(self):
        return self.rows

    def fetchone(self):
        return next(self.rows, None)

    def fetchall(self):
        return list(self.rows)


class MapRemoved(sqlite3.ProgrammingError):
    """A previously acquired set was removed, not a query failure on another set."""


class _ReadOnly:
    """Per-thread cached connection, closed across workers before its set is removed."""
    def __init__(self, lib, path):
        self.lib, self.path = lib, path
        self.state = _set(lib, path)
        self.library = _library(lib)
        self.generation = self.state.generation
        self.closed = self.retired = False
        self.db = None
        self.geometry = None
        self.geometry_checked = False
        self.functions = {}
        self.lock = threading.RLock()
        with self.state.handles_lock:
            self.state.handles.add(self)

    def close(self, retire=False):
        with self.lock:
            self.closed = True
            self.retired = self.retired or retire
            if self.db is not None:
                self.db.close()
                self.db = None
            if self.geometry is not None:
                self.geometry.close()
                self.geometry = None
            with self.state.handles_lock:
                self.state.handles.discard(self)

    def create_function(self, name, nargs, func, **options):
        with self.lock:
            self.functions[name] = (nargs, func, options)
            if self.db is not None:
                self.db.create_function(name, nargs, func, **options)

    @contextmanager
    def reading(self):
        if self.closed:
            error = MapRemoved if self.retired else sqlite3.ProgrammingError
            raise error('Map query handle has been released')
        with self.library.reading(), self.state.reading(), self.lock:
            if self.retired:
                raise MapRemoved('Map set has been removed')
            if self.closed or self.generation != self.state.generation:
                raise sqlite3.ProgrammingError('Map query handle has been released')
            yield

    @contextmanager
    def cursor(self, sql, args=()):
        with self.reading():
            if self.db is None:
                self.db = sqlite3.connect(ro_uri(self.path), uri=True, check_same_thread=False)
                self.db.execute('PRAGMA query_only=ON')
                for name, (nargs, func, options) in self.functions.items():
                    self.db.create_function(name, nargs, func, **options)
            cursor = self.db.execute(sql, args)
            try:
                yield cursor
            finally:
                cursor.close()

    def execute(self, sql, args=()):
        with self.cursor(sql, args) as rows:
            return _Rows(list(rows))

    def rows(self, sql, args=()):
        """Stream SQL aggregates under a read lease rather than materializing all groups."""
        with self.cursor(sql, args) as rows:
            yield from rows

    def _geometry(self):
        if not self.geometry_checked:
            marker = (install.map_set(self.path.parents[2]) or {}).get('geometry')
            if marker is not None:
                if not isinstance(marker, dict) or marker.get('layout') != geometry_pair.LAYOUT:
                    raise ValueError('Unsupported geometry layout')
                self.geometry = Geometry(self.path.parents[2])
            self.geometry_checked = True
        return self.geometry

    def tile_features(self, bounds):
        if self.path.name == 'national.sqlite':
            with self.reading():
                geometry = self._geometry()
                if geometry is not None:
                    return geometry.tile(*bounds)
        return self.execute(TILE_FEATURES, bounds)

    def place_importance(self, bounds_and_name):
        with self.reading():
            geometry = self._geometry()
            if geometry is not None:
                return geometry.place_importance(*bounds_and_name)
        return self.execute(PLACE_IMPORTANCE, bounds_and_name).fetchone()[0]


def close_all(lib):
    with releasing(lib):
        pass


@contextmanager
def releasing(lib, name=None):
    """Exclude reads only on the affected set; release every worker FD before deletion."""
    lib = Path(lib).resolve()
    if name is not None:
        units = {s.name: s.unit for s in installed_geo_dirs(lib)}
        unit = units.get(name, lib / 'derived/geo/maps' / name)
        states = [_set(lib, unit / 'derived/geo/national.sqlite')]
    else:
        states = None
    library = _library(lib)
    # A library-wide release is an outer writer, so it cannot hold alpha's
    # writer while a beta reader is trying to finish an overlap check on alpha.
    with library.reading() if name is not None else library.releasing():
        if states is None:
            with _gate:
                _generations[lib] = _generations.get(lib, 0) + 1
                states = [state for (owner, _), state in _sets.items() if owner == lib]
        with ExitStack() as stack:
            for state in states:
                stack.enter_context(state.releasing(retire=name is not None))
            yield



def stamp(path):
    try:
        s = path.stat()
        return s.st_mtime_ns, s.st_size, s.st_ino
    except OSError:
        return None


def _state(lib):
    return _read_state(lib)


class _Connections(dict):
    """The thread owns its cache; thread exit closes it without cyclic GC.

    The set also owns the handles until close, so removal cannot miss an open
    connection during cache teardown. Closed handles leave the strong registry.
    """
    def __del__(self):
        for _, handle in self.values():
            handle.close()


def _read_state(lib):
    lib = Path(lib).resolve()
    token = (lib, _generations.get(lib, 0), stamp(lib / install.REGISTRY), stamp(lib / 'map-set.json'),
             stamp(lib / 'pack.json'), stamp(lib / 'derived/geo/maps'))
    if getattr(_tls, 'token', None) != token:
        _tls.boxes = {}
        try:
            names = sorted(install.map_dirs(lib))
            sets = tuple(MapSet(name, install.map_unit(lib, name)) for name in names) or (MapSet('base', lib),)
        except (install.Refused, ValueError):
            sets = (MapSet('base', lib),)  # read only the trusted flat data, never guessed registry paths
        old = getattr(_tls, 'connections', {})
        valid = {s.unit.resolve() for s in sets}
        keep = {}
        same_library = getattr(_tls, 'token', (None,))[0] == lib
        for path, (sig, db) in old.items():
            if same_library and _unit(lib, path) in valid and not db.closed:
                keep[path] = (sig, db)
            else:
                db.close()
        _tls.connections = _Connections(keep)
        old.clear()  # ownership transferred, do not close retained handles
        _tls.sets = sets
        _tls.token = token
    return _tls


def installed_geo_dirs(lib):
    """Every registered map, or the flat map in a library without a registry."""
    return _state(lib).sets


def connection(lib, path):
    """Reuse a per-thread connection until its file changes or its set is released."""
    return _connection(lib, path)


def _connection(lib, path):
    lib = Path(lib).resolve()
    state = _state(lib)
    path = Path(path).resolve()
    # Cover acquisition as well as execution: removal cannot miss a handle
    # registered between the file stamp and its first query.
    with _library(lib).reading(), _set(lib,path).reading():
        sig = stamp(path)
        if sig is not None and path.name == 'national.sqlite':
            unit = _unit(lib, path)
            sig = (sig, stamp(unit / 'map-set.json'), stamp(unit / geometry_pair.INDEX),
                   stamp(unit / geometry_pair.BLOCKS))
        old_sig, db = state.connections.get(path, (None, None))
        if db is not None and (old_sig != sig or db.closed):
            db.close()
            db = None
            del state.connections[path]
        if sig is None:
            return None
        if db is None:
            db = _ReadOnly(lib, path)
            state.connections[path] = (sig, db)
        return db


def databases(lib, filename):
    return [db for unit in installed_geo_dirs(lib)
            if (db := connection(lib, unit.geo / filename)) is not None]


def union_rows(dbs, sql, args=(), key=lambda row: row[0], later_sql=None):
    """Union by a global key, preserving the first row and stable source order.

    later_sql can omit shared low-zoom rows in all but the first database.
    """
    return unique_rows((db.execute(later_sql if index and later_sql else sql, args)
                        for index, db in enumerate(dbs)), key)


def unique_rows(groups, key):
    out, seen = [], set()
    for group in groups:
        for row in group:
            k = key(row)
            if k not in seen:
                seen.add(k)
                out.append(row)
    return out


def _box(lib, unit):
    state = _state(lib)
    path = unit.unit / 'map-set.json'
    sig = stamp(path)
    if path not in state.boxes or state.boxes[path][0] != sig:
        try:
            box = json.loads(path.read_text(encoding='utf-8')).get('box')
        except (OSError, ValueError, TypeError, AttributeError):
            box = None
        state.boxes[path] = (sig, box)
    return state.boxes[path][1]


def first_tile(lib, filename, z, x, y, column='png'):
    """First tile found, preferring units whose optional map-set box contains its centre."""
    lon = (x + .5) / 2 ** z * 360 - 180
    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + .5) / 2 ** z))))

    def preference(unit):
        try:
            box = _box(lib, unit)
            return not (box and box[0] <= lon <= box[2] and box[1] <= lat <= box[3])
        except (OSError, ValueError, TypeError, IndexError):
            return True

    if column not in ('png', 'jpg'):
        raise ValueError('Unknown tile column')
    for unit in sorted(installed_geo_dirs(lib), key=preference):
        db = connection(lib, unit.geo / filename)
        if db is not None:
            try:
                row = db.execute(f'SELECT {column} FROM tile WHERE z=? AND x=? AND y=?', (z, x, y)).fetchone()
                if row:
                    return row[0]
            except sqlite3.OperationalError:
                pass  # optional layer still being built
    return None


def shared_atlas(lib):
    """The root atlas left by older migrations, unless a flat unit already reads it."""
    path = Path(lib).resolve() / 'library-data/geography/resources/atlas.sqlite'
    if path.is_file() and all(path.resolve() != s.atlas.resolve() for s in installed_geo_dirs(lib)):
        return path
    return None


def data_token(lib):
    """Sorted names and exact database stamps, including WALs while a builder runs."""
    token = tuple((s.name, str(s.unit), tuple((p.name, stamp(p)) for p in sorted(s.geo.glob('*.sqlite*'))),
                   stamp(s.unit / 'map-set.json'), stamp(s.unit / geometry_pair.INDEX), stamp(s.unit / geometry_pair.BLOCKS),
                   stamp(s.atlas), stamp(Path(str(s.atlas) + '-wal')),
                   stamp(s.geo / 'national-status.json')) for s in installed_geo_dirs(lib))
    atlas = shared_atlas(lib)
    return (token + (('shared-atlas', str(atlas), stamp(atlas), stamp(Path(str(atlas) + '-wal'))),)
            if atlas is not None else token)
