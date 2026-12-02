"""Kopiuje miniatury zdjęć ofert (publiczne zdjęcia z Allegro) do folderu img/ tej strony.

Gmail i inne programy pocztowe często nie wczytują zdjęć prosto z serwera Allegro, dlatego maile i strona
statusu używają kopii z tej strony: img/<numer_oferty>.jpg (kwadrat 240×240, białe tło).
Lista zdjęć pochodzi z publicznej funkcji product_images() – tylko numer oferty i adres zdjęcia.
"""
import io
import json
import os
import re
import urllib.request

from PIL import Image

API = "https://pchjpokgnknvvoqprmdf.supabase.co/rest/v1/rpc/product_images"
KEY = "sb_publishable_zmggf3D7ua5Z29oN3eglNA_Yv-IdchZ"
OUT = os.path.join(os.path.dirname(__file__), "..", "img")
SIZE = 240


def main():
    req = urllib.request.Request(API, data=b"{}", method="POST",
                                 headers={"apikey": KEY, "Content-Type": "application/json"})
    rows = json.load(urllib.request.urlopen(req, timeout=60))
    os.makedirs(OUT, exist_ok=True)
    made = 0
    for r in rows:
        oid, url = str(r.get("offer_id") or ""), r.get("url") or ""
        if not re.fullmatch(r"\d{6,20}", oid) or not url.startswith("https://a.allegroimg.com/"):
            continue
        path = os.path.join(OUT, f"{oid}.jpg")
        if os.path.exists(path):
            continue
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                         timeout=30).read()
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            im.thumbnail((SIZE, SIZE), Image.LANCZOS)
            bg = Image.new("RGB", (SIZE, SIZE), (255, 255, 255))
            bg.paste(im, ((SIZE - im.width) // 2, (SIZE - im.height) // 2))
            bg.save(path, "JPEG", quality=82, optimize=True, progressive=True)
            made += 1
        except Exception as e:  # noqa: BLE001
            print("pominięto", oid, type(e).__name__)
    print("nowe miniatury:", made, "z", len(rows))


if __name__ == "__main__":
    main()
