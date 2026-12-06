"""Verify the compact spatial index and feature blocks in a staged map."""

import hashlib
import json
import zlib
from struct import Struct


INDEX = 'derived/geo/national.lbix'
BLOCKS = 'derived/geo/national.lbgeom'
LEGACY = 'derived/geo/national.sqlite'
FILES = frozenset((INDEX, BLOCKS))
LAYOUT = 'spatial-block-v2'

HEADER = Struct('<4sIIQIQ')
DIRECTORY = Struct('<QI')
LEAF = Struct('<ffffBBI')
NODE = Struct('<ffffBBIH')
RECORD = Struct('<IHHIII')
U32 = Struct('<I')
MAX_BLOCK = 4 * 1024**2


def _read(stream, size):
    data = stream.read(size)
    if len(data) != size:
        raise ValueError('Truncated compact geometry')
    return data


def _hash(stream):
    result = hashlib.file_digest(stream, 'sha256').hexdigest()
    stream.seek(0)
    return result


def index_layout(index, length, features):
    magic_and_version = _read(index, 6)
    levels = int.from_bytes(_read(index, 2), 'little')
    if magic_and_version != b'LBIX\x01\x00' or not 1 <= levels <= 32:
        raise ValueError('Invalid spatial index version or depth')
    lengths = [U32.unpack(_read(index, U32.size))[0] for _ in range(levels)]
    if lengths[0] != features * LEAF.size or any(n % NODE.size for n in lengths[1:]):
        raise ValueError('Invalid spatial index level sizes or feature count')
    if index.tell() + NODE.size + sum(lengths) != length:
        raise ValueError('Incorrect spatial index length')
    root = NODE.unpack(_read(index, NODE.size))
    stride = NODE.size if levels > 1 else LEAF.size
    if root[-2] != 0 or root[-1] * stride != lengths[-1]:
        raise ValueError('Invalid spatial index root')
    return lengths, root[-2], root[-1]


def inflate_block(blocks, size):
    decoder = zlib.decompressobj(-zlib.MAX_WBITS)
    raw = decoder.decompress(_read(blocks, size), MAX_BLOCK + 1)
    if len(raw) > MAX_BLOCK or decoder.unconsumed_tail:
        raise ValueError('Oversized inflated geometry block')
    if not decoder.eof or decoder.unused_data:
        raise ValueError('Invalid compressed geometry block')
    return raw


def _check_block(index, raw, count, style_count):
    name_base = RECORD.size * count
    if len(raw) < name_base:
        raise ValueError('Truncated geometry block records')
    geometry_base = RECORD.unpack_from(raw)[4]
    if not name_base <= geometry_base <= len(raw):
        raise ValueError('Invalid geometry payload start')
    for row in range(count):
        ident, style, name_size, name, geometry, size = RECORD.unpack_from(raw, row * RECORD.size)
        leaf_id = LEAF.unpack(_read(index, LEAF.size))[-1]
        if ident != leaf_id or style >= style_count:
            raise ValueError('Spatial leaf does not match its block record')
        name_end = name if name_size == 65535 else name + name_size
        if not (name_base <= name <= name_end <= geometry_base <= geometry <= geometry + size <= len(raw)):
            raise ValueError('Invalid geometry record pointers')


def read_styles(blocks, length, count, directory, style_length):
    style_start = directory + count * DIRECTORY.size
    if not HEADER.size <= directory or style_length > MAX_BLOCK or style_start + style_length != length:
        raise ValueError('Invalid geometry directory')
    blocks.seek(style_start)
    styles = json.loads(_read(blocks, style_length))
    if not isinstance(styles, list) or not all(
        isinstance(s, list) and len(s) == 3 and isinstance(s[0], str)
        and (isinstance(s[1], str) or s[1] is None) and type(s[2]) is int and 0 <= s[2] <= 255
        for s in styles
    ):
        raise ValueError('Invalid geometry styles')
    return styles


def block_header(blocks):
    magic, capacity, count, directory, style_length, features = HEADER.unpack(_read(blocks, HEADER.size))
    if magic != b'LBG2' or not 1 <= capacity <= 1023 or count != (features + capacity - 1) // capacity:
        raise ValueError('Invalid geometry block header or feature count')
    return capacity, count, directory, style_length, features


def _check_blocks(index, blocks, length, capacity, count, directory, style_length, features):
    styles = read_styles(blocks, length, count, directory, style_length)
    end = HEADER.size
    for n in range(count):
        blocks.seek(directory + n * DIRECTORY.size)
        offset, size = DIRECTORY.unpack(_read(blocks, DIRECTORY.size))
        if offset != end or not 0 < size <= MAX_BLOCK or offset + size > directory:
            raise ValueError('Invalid or oversized compressed geometry block')
        blocks.seek(offset)
        raw = inflate_block(blocks, size)
        _check_block(index, raw, min(capacity, features - n * capacity), len(styles))
        end = offset + size
    if end != directory:
        raise ValueError('Unexpected data before geometry directory')


def verify(unit, manifest):
    """Check a pair only when it is present in the staged map."""
    files = manifest['files']
    if 'geometry' not in manifest and not FILES.intersection(files) and not any((unit / name).exists() for name in FILES):
        return
    marker = manifest.get('geometry')
    if not isinstance(marker, dict) or marker.get('layout') != LAYOUT:
        raise ValueError('Unsupported geometry layout')
    if not FILES <= files.keys():
        raise ValueError('The geometry pair is incomplete')
    with (unit / INDEX).open('rb') as index, (unit / BLOCKS).open('rb') as blocks:
        if _hash(index) != marker.get('index_sha256'):
            raise ValueError('Spatial index checksum mismatch')
        if _hash(blocks) != marker.get('blocks_sha256'):
            raise ValueError('Geometry blocks checksum mismatch')
        capacity, count, directory, style_length, features = block_header(blocks)
        index_layout(index, files[INDEX], features)
        _check_blocks(index, blocks, files[BLOCKS], capacity, count, directory, style_length, features)
    if LEGACY not in files:
        raise ValueError('This Lastbook version requires national.sqlite alongside the geometry pair')
