#!/usr/bin/env python3
"""Draw the olmplane logo: olmplane.svg, and olmplane.png if rsvg-convert is there.

A mountain (Olympus) made of planes, one of them highlighted.
"""
import pathlib
import shutil
import subprocess

BACKGROUND = '#17223F'
# Layers from the bottom up: half of the width, colour
LAYERS = [
    (220, '#3A4888'),
    (182, '#FFB938'),
    (144, '#5566B0'),
    (106, '#A9B4E8'),
    (68, '#F4F1FF'),
]
SIZE = 512
TOP = 126       # centre of the top layer
STEP = 50       # distance between the centres of two layers
FLATNESS = .42  # height of a layer relative to its width
GAP = 14        # how much wider the background-coloured edge under a layer is
PNG_SIZE = 1024


def plane(y, w, colour):
    x, h = SIZE // 2, w * FLATNESS
    points = [(x - w, y), (x, y - h), (x + w, y), (x, y + h)]
    return '<polygon fill="%s" points="%s"/>' % (colour, ' '.join('%g,%g' % p for p in points))


def svg():
    shapes = []
    for i, (width, colour) in enumerate(LAYERS):
        y = TOP + STEP * (len(LAYERS) - 1 - i)
        if i:
            shapes.append(plane(y, width + GAP, BACKGROUND))
        shapes.append(plane(y, width, colour))
    return '\n  '.join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" role="img" aria-label="olmplane">',
        f'<rect width="{SIZE}" height="{SIZE}" fill="{BACKGROUND}"/>',
        *shapes]) + '\n</svg>\n'


if __name__ == '__main__':
    target = pathlib.Path(__file__).with_name('olmplane.svg')
    target.write_text(svg())
    if shutil.which('rsvg-convert'):
        subprocess.run(['rsvg-convert', '-w', str(PNG_SIZE), '-h', str(PNG_SIZE), str(target),
                        '-o', str(target.with_suffix('.png'))], check=True)
    else:
        print('rsvg-convert not found (librsvg), PNG not updated')
