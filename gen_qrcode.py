import os
import segno

BASE = os.path.dirname(os.path.abspath(__file__))
URL = "https://hpr61993-hash.github.io/"
OUT = os.path.join(BASE, "assets", "qrcode.png")

qr = segno.make(URL, error="h")
qr.save(OUT, scale=16, border=4, dark="#0e0b1e", light="white")
print("已生成：", OUT)
print("内容：", URL)
