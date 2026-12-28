import pybmp
import sys

def convert_rgb(r, g, b, a=255):
    r2 = (r >> 6) & 0b11
    g2 = (g >> 6) & 0b11
    b2 = (b >> 6) & 0b11
    a2 = (a >> 6) & 0b11    
    return (r2 << 6) | (g2 << 4) | (b2 << 2) | a2

if __name__ == "__main__":
    path = sys.argv[1]

    print("Converting %s"%path)

    try:
        bmp = pybmp.open(path)
    except:
        print("Unable to open %s"%path)
        sys.exit(1)

    size = bmp.size

    if size != (16,16):
        print("The file size must be 16x16")
        sys.exit(1)

    raw = bytearray()

    for j in range(size[1]):
        for i in range(size[0]):
            raw.append(convert_rgb(*bmp.get_pixel(i, j)))

    b = bytes(raw)
    output = "output.spr"
    with open(output, "wb") as f:
        f.write(b)

    print("Wiritten in %s"%output)
