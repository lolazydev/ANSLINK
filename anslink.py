import pybmp
import sys
from imageconvert import ImageConvert
from PIL import Image

def convert_rgb(r, g, b, a=255):
    r2 = (r >> 6) & 0b11
    g2 = (g >> 6) & 0b11
    b2 = (b >> 6) & 0b11
    a2 = (a >> 6) & 0b11    
    return (r2 << 6) | (g2 << 4) | (b2 << 2) | a2

if __name__ == "__main__":
    path = sys.argv[1]

    output = "output.spr" if len(sys.argv) < 3 else sys.argv[2]

    print("Welcome to ANSLINK (Alpha Numworks Sprite LINK)")
    print(f"> Converting {path} into {output}\n")

    if not path.endswith(".bmp"):
        newpath = "".join(path.split(".")[:-1]) + ".bmp"
        print("> Your file is not a .bmp file. Trying to convert it...")
        ImageConvert.convert(path, newpath)
        print(f"> Done! here it is: {newpath}\n")

        path = newpath

    img = Image.open(path)
    if img.size != (16, 16):
        newpath = "working." + path
        print(f"> Your file is not a 16x16 picture. Trying to resize it...")
        res = img.resize((16,16))
        res.save(newpath)
        print(f"> Done! here it is: {newpath}\n")
        path = newpath

    try:
        bmp = pybmp.open(path)
    except:
        print("! Unable to open %s"%path)
        sys.exit(1)


    size = bmp.size

    if size != (16,16):
        print("! The file size must be 16x16")
        sys.exit(1)

    raw = bytearray()

    print("> Converting: %s..."%path)

    for j in range(size[1]):
        for i in range(size[0]):
            raw.append(convert_rgb(*bmp.get_pixel(i, j)))

    b = bytes(raw)
    with open(output, "wb") as f:
        f.write(b)

    print("> Done! written in %s"%output)
