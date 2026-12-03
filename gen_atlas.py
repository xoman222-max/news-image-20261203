#!/usr/bin/env python3
"""Build-time font atlas for the 3 December 2026 news image.

Build-time tool only (needs PIL). The entry program (main.py) is pure
stdlib and only reads atlas.bin at run time.

Format ATLAS2:
  magic b"ATLAS2", u32 font_count
  per font: u8 name_len, name bytes, u16 pixel_size, u16 ascent,
            u16 line_height, u16 glyph_count
  per glyph: u32 codepoint, i16 x_offset, i16 y_offset, u16 width,
             u16 height, u16 advance_64, u32 blob_offset, u32 blob_len
  then the concatenated 8-bit grayscale glyph bitmaps.
x_offset/y_offset are relative to the pen position on the baseline;
y_offset is negative above the baseline. advance_64 is advance in 1/64 px.
"""
import struct

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/noto"
SERIF_BOLD = FONT_DIR + "/NotoSerif-Bold.ttf"
SERIF_REG = FONT_DIR + "/NotoSerif-Regular.ttf"
SERIF_ITALIC = FONT_DIR + "/NotoSerif-Italic.ttf"

# (atlas name, font file, pixel size)
FONT_SPECS = [
    ("mast", SERIF_BOLD, 54),
    ("date", SERIF_BOLD, 30),
    ("num", SERIF_BOLD, 26),
    ("hero", SERIF_BOLD, 20),
    ("feat", SERIF_BOLD, 14),
    ("deck", SERIF_REG, 11),
    ("list", SERIF_REG, 10),
    ("listb", SERIF_BOLD, 10),
    ("sub", SERIF_ITALIC, 14),
    ("stamp", SERIF_BOLD, 9),
    ("small", SERIF_REG, 9),
    ("tiny", SERIF_BOLD, 8),
]

CODEPOINTS = [chr(c) for c in range(32, 127)] + [
    "\u2014", "\u2013", "\u00b7", "\u2018", "\u2019", "\u201c", "\u201d",
    "\u20ac", "\u2026", "\u00d7", "\u00b0", "\u2010", "\u00a3", "\u00a7",
]


def rasterise(font, ch, px):
    """Return (xoff, yoff, w, h, advance64, bitmap bytes) for one glyph."""
    canvas = Image.new("L", (px * 3, px * 3), 0)
    pen = ImageDraw.Draw(canvas)
    pen.text((px, px), ch, font=font, fill=255)
    box = canvas.getbbox()
    advance = font.getlength(ch)
    if box is None:
        return (0, 0, 0, 0, int(round(advance * 64)), b"")
    x0, y0, x1, y1 = box
    ascent, _descent = font.getmetrics()
    baseline = px + ascent
    data = canvas.crop(box).tobytes()
    return (x0 - px, y0 - baseline, x1 - x0, y1 - y0,
            int(round(advance * 64)), data)


def build():
    header = bytearray()
    header += b"ATLAS2"
    header += struct.pack(">I", len(FONT_SPECS))
    blobs = bytearray()
    for name, path, px in FONT_SPECS:
        font = ImageFont.truetype(path, px)
        ascent, descent = font.getmetrics()
        line_height = ascent + descent
        glyphs = []
        for ch in CODEPOINTS:
            xo, yo, w, h, adv, data = rasterise(font, ch, px)
            offset = len(blobs)
            blobs += data
            glyphs.append((ord(ch), xo, yo, w, h, adv, offset, len(data)))
        name_b = name.encode("ascii")
        header += struct.pack(">B", len(name_b)) + name_b
        header += struct.pack(">HHHH", px, ascent, line_height, len(glyphs))
        for g in glyphs:
            header += struct.pack(">IhhHHHII", *g)
    return bytes(header) + bytes(blobs)


if __name__ == "__main__":
    data = build()
    with open("atlas.bin", "wb") as f:
        f.write(data)
    print("atlas.bin bytes:", len(data))
