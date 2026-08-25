import struct, zlib

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def in_rr(x, y, x0, y0, x1, y1, r):
    if x < x0 or x > x1 or y < y0 or y > y1:
        return False
    if x < x0 + r and y < y0 + r:
        return (x - x0 - r) ** 2 + (y - y0 - r) ** 2 <= r * r
    if x > x1 - r and y < y0 + r:
        return (x - (x1 - r)) ** 2 + (y - y0 - r) ** 2 <= r * r
    if x < x0 + r and y > y1 - r:
        return (x - x0 - r) ** 2 + (y - (y1 - r)) ** 2 <= r * r
    if x > x1 - r and y > y1 - r:
        return (x - (x1 - r)) ** 2 + (y - (y1 - r)) ** 2 <= r * r
    return True

def make_icon(S):
    c1 = (10, 132, 255)
    c2 = (90, 200, 250)
    buf = bytearray()
    for y in range(S):
        buf.append(0)  # PNG filter type 0
        for x in range(S):
            t = y / S
            col = lerp(c1, c2, t)
            if in_rr(x, y, S * 0.14, S * 0.20, S * 0.14 + S * 0.42, S * 0.20 + S * 0.42, S * 0.07):
                col = (255, 255, 255)
            elif in_rr(x, y, S * 0.44, S * 0.40, S * 0.44 + S * 0.42, S * 0.40 + S * 0.42, S * 0.07):
                col = (235, 247, 255)
            buf += bytes((col[0], col[1], col[2]))
    return bytes(buf)

def write_png(path, w, h, data):
    def chunk(typ, body):
        return struct.pack('>I', len(body)) + typ + body + struct.pack('>I', zlib.crc32(typ + body) & 0xffffffff)
    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    comp = zlib.compress(data, 9)
    with open(path, 'wb') as f:
        f.write(sig + chunk(b'IHDR', ihdr) + chunk(b'IDAT', comp) + chunk(b'IEND', b''))

write_png('icon-192.png', 192, 192, make_icon(192))
write_png('icon-512.png', 512, 512, make_icon(512))
print('icons generated')
