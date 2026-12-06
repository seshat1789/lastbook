"""Both map representations must feed the existing renderer and release together with SQLite."""

from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import struct
import tempfile
import unittest
import zlib

from engine import map_sets
from engine.setup import geometry_pair as pair, install


def _encoded(*values):
    result = bytearray()
    for signed in values:
        value = (signed << 1) ^ (signed >> 31)
        while value >= 128:
            result.append((value & 127) | 128)
            value >>= 7
        result.append(value)
    return bytes(result)


def _unit(path, name, compact, city='Stadt'):
    database = path / pair.LEGACY
    database.parent.mkdir(parents=True)
    # Keep packed order distinct from feature-ID order. The city point also exercises
    # the exact-name ranking lookup whose SQLite path tests the minimum corner.
    rows = [(9, 'road', 'primary', None, 12, (4., 7., 48., 50., 12, 24), (1, 2, 4_000_000, 49_000_000, -14, 78)),
            (2, 'place', 'city', city, 8, (6., 6., 49., 49., 8, 24), (1, 1, 6_000_000, 49_000_000))]
    with closing(sqlite3.connect(database)) as conn, conn:
        conn.execute('CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)')
        conn.execute('INSERT INTO meta VALUES (?,?)', ('region', name))
        if not compact:
            conn.execute('CREATE TABLE feat (id INTEGER PRIMARY KEY, layer TEXT, cls TEXT, name TEXT, minz INTEGER, geom BLOB)')
            conn.execute('CREATE VIRTUAL TABLE feat_idx USING rtree (id,minx,maxx,miny,maxy,minz,maxz)')
            for ident, layer, kind, label, zoom, bounds, geom in rows:
                conn.execute('INSERT INTO feat VALUES (?, ?, ?, ?, ?, ?)',
                             (ident, layer, kind, label, zoom, struct.pack(f'<{len(geom)}i', *geom)))
                conn.execute('INSERT INTO feat_idx VALUES (?, ?, ?, ?, ?, ?, ?)', (ident, *bounds))
    files = {pair.LEGACY: database.stat().st_size}
    marker = {'name': name, 'files': files}
    if compact:
        index = (b'LBIX\1\0\1\0' + pair.U32.pack(len(rows) * pair.LEAF.size)
                 + pair.NODE.pack(4., 7., 48., 50., 8, 24, 0, len(rows))
                 + b''.join(pair.LEAF.pack(*bounds, ident) for ident, _, _, _, _, bounds, _ in rows))
        directory, labels, geometry = bytearray(), bytearray(), bytearray()
        names_base = len(rows) * pair.RECORD.size
        geometry_base = names_base + sum(len(label.encode()) for _, _, _, label, _, _, _ in rows if label)
        for style, (ident, _, _, label, _, _, geom) in enumerate(rows):
            name_bytes = label.encode() if label else b''
            encoded = _encoded(*geom)
            directory += pair.RECORD.pack(ident, style, len(name_bytes) if label else 65535,
                                          names_base + len(labels), geometry_base + len(geometry), len(encoded))
            labels += name_bytes
            geometry += encoded
        compressor = zlib.compressobj(wbits=-15)
        blocks = compressor.compress(directory + labels + geometry) + compressor.flush()
        styles = json.dumps([(layer, kind, zoom) for _, layer, kind, _, zoom, _, _ in rows]).encode()
        blob = (pair.HEADER.pack(b'LBG2', 128, 1, pair.HEADER.size + len(blocks), len(styles), len(rows))
                + blocks + pair.DIRECTORY.pack(pair.HEADER.size, len(blocks)) + styles)
        for filename, data in ((pair.INDEX, index), (pair.BLOCKS, blob)):
            (path / filename).write_bytes(data)
            files[filename] = len(data)
        marker['geometry'] = {'layout': pair.LAYOUT, 'index_sha256': hashlib.sha256(index).hexdigest(),
                              'blocks_sha256': hashlib.sha256(blob).hexdigest()}
    (path / 'map-set.json').write_text(json.dumps(marker), encoding='utf-8')
    return path


class MapGeometry(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.lib = self.root / 'library'
        self.lib.mkdir()
        self.addCleanup(map_sets.close_all, self.lib)

    def add(self, name, compact, label='Stadt', directory=None):
        unit = _unit(self.root / (directory or name), name, compact, label)
        install.add_map(self.lib, name, unit)
        return map_sets.connection(self.lib, install.map_unit(self.lib, name) / pair.LEGACY)

    def test_exact_tile_rows_and_place_importance_in_both_formats(self):
        legacy = self.add('DE', False)
        compact = self.add('eu-de', True)
        for bounds in [(4., 7., 48., 50., 16), (4., 7., 48., 50., 8), (9., 10., 49., 50., 16)]:
            old = legacy.tile_features(bounds).fetchall()
            self.assertEqual(compact.tile_features(bounds), old)
        self.assertEqual([row[0] for row in compact.tile_features((4., 7., 48., 50., 16))], [2, 9])
        for bounds in [(5., 7., 48., 50., 'Stadt'), (5., 7., 48., 50., 'Dorf'), (4., 5., 48., 50., 'Stadt')]:
            self.assertEqual(compact.place_importance(bounds), legacy.place_importance(bounds))
        self.assertEqual(compact.place_importance((5., 7., 48., 50., 'Stadt')), 0)
        self.assertEqual(compact.execute("SELECT value FROM meta WHERE key='region'").fetchone(), ('eu-de',))

    def test_windows_replacement_closes_pair_and_keeps_other_map(self):
        old = self.add('eu-de', True)
        other = self.add('DE', False)
        bounds = (4., 7., 48., 50., 16)
        self.assertEqual(old.tile_features(bounds)[0][3], 'Stadt')
        other_rows = other.tile_features(bounds).fetchall()
        pair_before = old.geometry
        token = map_sets.data_token(self.lib)
        new = self.add('eu-de', True, 'Neue Stadt', directory='updated')
        self.assertIsNot(old, new)
        self.assertTrue(pair_before.index.closed and pair_before.blocks.closed)
        with self.assertRaises(map_sets.MapRemoved):
            old.tile_features(bounds)
        self.assertEqual(new.tile_features(bounds)[0][3], 'Neue Stadt')
        self.assertNotEqual(map_sets.data_token(self.lib), token)
        self.assertIs(other, map_sets.connection(self.lib, install.map_unit(self.lib, 'DE') / pair.LEGACY))
        self.assertEqual(other.tile_features(bounds).fetchall(), other_rows)


if __name__ == '__main__':
    unittest.main()
