"""Build a portable screenshot comparison. Python 3.8+, standard library."""
import argparse
import base64
import struct
from pathlib import Path


def read_image(path):
    data = Path(path).read_bytes()
    if data.startswith(b'\x89PNG\r\n\x1a\n') and data[12:16] == b'IHDR' and len(data) >= 33:
        kind = 'png'
        size = struct.unpack('>II', data[16:24])
    elif data.startswith(b'\xff\xd8'):
        kind = 'jpeg'
        i = 2
        while i + 4 <= len(data) and data[i] == 255:
            if data[i+1] == 255:
                i += 1
                continue
            marker = data[i+1]
            length = int.from_bytes(data[i+2:i+4], 'big')
            if length < 2 or i+2+length > len(data) or marker == 218:
                raise ValueError('Invalid JPEG header')
            if marker in (192, 193, 194) and length >= 8:
                size = struct.unpack('>HH', data[i+5:i+9])[::-1]
                break
            i += 2 + length
        else:
            raise ValueError('Unsupported JPEG')
    else:
        raise ValueError('Expected PNG or JPEG')
    if min(size) < 1 or max(size) > 16384 or size[0]*size[1] > 12000000:
        raise ValueError('Use captures up to 12 MP and 16384 pixels per axis')
    return size, 'data:image/' + kind + ';base64,' + base64.b64encode(data).decode()


def build(before, after, output):
    size, a = read_image(before)
    other, b = read_image(after)
    if size != other:
        raise ValueError(f'Capture sizes differ {size} vs {other}. Match viewports first.')
    page = Path(__file__).with_name('viewer.html').read_text(encoding='utf8')
    with open(output, 'x', encoding='utf8') as target:
        target.write(page.replace('@FIRST@', a).replace('@SECOND@', b))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('before', 'after', 'output'):
        parser.add_argument(name)
    try:
        build(**vars(parser.parse_args()))
    except (ValueError, OSError) as error:
        parser.error(str(error))
