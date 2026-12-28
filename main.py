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

    bmp = pybmp.open(path)
    size = bmp.size

    raw = bytearray()

    for j in range(size[1]):
        for i in range(size[0]):
            print(bmp.get_pixel(i, j))            
            raw.append(convert_rgb(*bmp.get_pixel(i, j)))

    b = bytes(raw)

    with open("output.spr", "wb") as f:
        f.write(b)
