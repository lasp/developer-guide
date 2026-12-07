"""Strip embedded metadata from PNG and JPEG files in place.

Screenshots and diagram exports carry text the page never shows: editor
source (a draw.io export holds its whole diagram and the host it was
drawn on), EXIF, XMP and comments. The guide is public, so this removes
those blocks and keeps everything needed to draw the image, colour
profiles included. A file that changes makes pre-commit fail, so the
stripped file can be reviewed and staged.
"""

import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'
# Text, EXIF and timestamp chunks; image data and colour chunks are kept
PNG_METADATA_CHUNKS = {b'tEXt', b'zTXt', b'iTXt', b'eXIf', b'tIME'}
# APP1 (EXIF, XMP), APP13 (Photoshop/IPTC) and COM; APP0, APP2 (ICC) and APP14 are kept
JPEG_METADATA_MARKERS = {0xE1, 0xED, 0xFE}


def strip_png(data: bytes) -> bytes:
    out = [PNG_SIGNATURE]
    pos = len(PNG_SIGNATURE)
    while pos < len(data):
        (length,) = struct.unpack('>I', data[pos:pos + 4])
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if chunk_type not in PNG_METADATA_CHUNKS:
            out.append(data[pos:end])
        pos = end
    return b''.join(out)


def strip_jpeg(data: bytes) -> bytes:
    out = [data[:2]]
    pos = 2
    while pos < len(data):
        if data[pos] != 0xFF:
            raise ValueError('malformed JPEG segment')
        marker = data[pos + 1]
        if marker == 0xDA:  # start of scan: the rest is image data
            out.append(data[pos:])
            break
        (length,) = struct.unpack('>H', data[pos + 2:pos + 4])
        end = pos + 2 + length
        if marker not in JPEG_METADATA_MARKERS:
            out.append(data[pos:end])
        pos = end
    return b''.join(out)


def main(paths: list[str]) -> int:
    changed = []
    for name in paths:
        path = Path(name)
        data = path.read_bytes()
        if data.startswith(PNG_SIGNATURE):
            stripped = strip_png(data)
        elif data.startswith(b'\xff\xd8'):
            stripped = strip_jpeg(data)
        else:
            raise ValueError(f'{name}: not a PNG or JPEG file')
        if stripped != data:
            path.write_bytes(stripped)
            changed.append(name)
    for name in changed:
        print(f'Stripped metadata from {name}')
    return 1 if changed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
