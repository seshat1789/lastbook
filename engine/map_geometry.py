"""Read an installed spatial-block map pair without loading whole files into memory."""

from array import array
from contextlib import ExitStack
from itertools import accumulate, groupby
import mmap
from pathlib import Path
import sys

from engine.setup import geometry_pair as pair


def _deltas(blob):
    """Restore the signed 32-bit geometry the existing renderer and deduper use."""
    values = array('i')
    value = shift = 0
    append = values.append
    for byte in blob:
        if shift == 28 and byte > 15:
            raise ValueError('Geometry delta exceeds 32 bits')
        value |= (byte & 127) << shift
        if byte & 128:
            shift += 7
        else:
            append((value >> 1) ^ -(value & 1))
            value = shift = 0
    if shift or not values or not 0 <= values[0] < len(values):
        raise ValueError('Invalid geometry delta stream')
    pos = 1
    for _ in range(values[0]):
        if pos >= len(values) or values[pos] < 0:
            raise ValueError('Invalid geometry point count')
        pos += 1 + 2 * values[pos]
    if pos != len(values):
        raise ValueError('Geometry point counts do not match the delta stream')
    if sys.byteorder != 'little':
        values.byteswap()
    return values.tobytes()


class Geometry:
    """Owned by one cached map handle; the set's writer releases it before replacing files."""

    def __init__(self, unit):
        unit = Path(unit)
        with ExitStack() as opening:
            self.index = opening.enter_context(self._mapping(unit / pair.INDEX))
            self.blocks = opening.enter_context(self._mapping(unit / pair.BLOCKS))
            self.capacity, self.count, self.directory, style_length, self.features = pair.block_header(self.blocks)
            lengths, start, count = pair.index_layout(self.index, len(self.index), self.features)
            self.level_offsets = tuple(accumulate((self.index.tell(), *lengths[:-1])))
            self.level_counts = (lengths[0] // pair.LEAF.size, *(n // pair.NODE.size for n in lengths[1:]))
            self.root = (len(lengths) - 1, start, count)
            self.styles = pair.read_styles(self.blocks, len(self.blocks), self.count, self.directory, style_length)
            self._open = opening.pop_all()

    @staticmethod
    def _mapping(path):
        with path.open('rb') as stream:
            return mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ)

    def close(self):
        self._open.close()

    def _matches(self, west, east, south, north, zoom, *, corner=False):
        stack = [self.root]
        remaining = sum(self.level_counts)
        while stack:
            level, start, count = stack.pop()
            remaining -= count
            if start + count > self.level_counts[level] or remaining < 0:
                raise ValueError('Invalid spatial index child range')
            record = pair.NODE if level else pair.LEAF
            start_offset = self.level_offsets[level]
            for position in range(start, start + count):
                x0, x1, y0, y1, min_zoom, _, *link = record.unpack_from(
                    self.index, start_offset + position * record.size)
                if min_zoom > zoom or x0 > east or x1 < west or y0 > north or y1 < south:
                    continue
                if level:
                    stack.append((level - 1, link[0], link[1]))
                elif not corner or (west <= x0 and south <= y0):
                    yield position, link[0]

    def _rows(self, matches, *, decode=True):
        # Decode each block at most once in this query, then restore feature-ID order for tiles.
        for number, positions in groupby(sorted(matches), key=lambda hit: hit[0] // self.capacity):
            offset, length = pair.DIRECTORY.unpack_from(self.blocks, self.directory + number * pair.DIRECTORY.size)
            if not (pair.HEADER.size <= offset < self.directory and 0 < length <= pair.MAX_BLOCK
                    and offset + length <= self.directory):
                raise ValueError('Invalid compressed geometry block bounds')
            self.blocks.seek(offset)
            raw = pair.inflate_block(self.blocks, length)
            table_size = min(self.capacity, self.features - number * self.capacity) * pair.RECORD.size
            if len(raw) < table_size:
                raise ValueError('Truncated geometry block records')
            geometry_base = pair.RECORD.unpack_from(raw)[4]
            for position, expected in positions:
                at = (position % self.capacity) * pair.RECORD.size
                ident, style, name_size, name, geometry, size = pair.RECORD.unpack_from(raw, at)
                name_end = name if name_size == 65535 else name + name_size
                if ident != expected or style >= len(self.styles) or not (
                    table_size <= name <= name_end <= geometry_base <= geometry <= geometry + size <= len(raw)
                ):
                    raise ValueError('Geometry record does not match the index')
                layer, kind, zoom = self.styles[style]
                label = None if name_size == 65535 else raw[name:name_end].decode('utf-8')
                bits = _deltas(raw[geometry:geometry + size]) if decode else None
                yield ident, layer, kind, label, zoom, bits

    def tile(self, west, east, south, north, zoom):
        return sorted(self._rows(self._matches(west, east, south, north, zoom)), key=lambda row: row[0])

    def place_importance(self, west, east, south, north, name):
        candidates = self._rows(self._matches(west, east, south, north, 10, corner=True), decode=False)
        return min((0 if kind == 'city' else 1 if kind == 'town' else 2
                    for _, layer, kind, label, _, _ in candidates if layer == 'place' and label == name), default=None)
