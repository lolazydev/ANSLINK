import pybmp
import sys
from imageconvert import ImageConvert
from PIL import Image
import argparse

should_log = False

def log(message):
    if should_log:
        print(message)

def convert_rgb(r, g, b, a=255):
    r2 = (r >> 6) & 0b11
    g2 = (g >> 6) & 0b11
    b2 = (b >> 6) & 0b11
    a2 = (a >> 6) & 0b11    
    return (r2 << 6) | (g2 << 4) | (b2 << 2) | a2

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="ANSLINK",
        description="A picture to sprite converter for alpha OS"
    )

    parser.add_argument('-o', '--output')
    parser.add_argument('-i', '--input')
    parser.add_argument('-v', '--verbose', action='store_true')

    args = parser.parse_args()

    if args.verbose:
        should_log = True

    path = args.input
    output = args.output

    log("Welcome to ANSLINK (Alpha Numworks Sprite LINK)")
    log(f"> Converting {path} into {output}\n")

    if not path.endswith(".bmp"):
        newpath = "".join(path.split(".")[:-1]) + ".bmp"
        log("> Your file is not a .bmp file. Trying to convert it...")
        ImageConvert.convert(path, newpath)
        log(f"> Done! here it is: {newpath}\n")

        path = newpath

    img = Image.open(path)
    if img.size != (16, 16):
        newpath = "working." + path
        log(f"> Your file is not a 16x16 picture. Trying to resize it...")
        res = img.resize((16,16))
        res.save(newpath)
        log(f"> Done! here it is: {newpath}\n")
        path = newpath

    try:
        bmp = pybmp.open(path)
    except:
        log("! Unable to open %s"%path)
        sys.exit(1)


    size = bmp.size

    if size != (16,16):
        log("! The file size must be 16x16")
        sys.exit(1)

    raw = bytearray()

    log("> Converting: %s..."%path)

    for j in range(size[1]):
        for i in range(size[0]):
            raw.append(convert_rgb(*bmp.get_pixel(i, j)))

    b = bytes(raw)
    with open(output, "wb") as f:
        f.write(b)

    log("> Done! written in %s"%output)
