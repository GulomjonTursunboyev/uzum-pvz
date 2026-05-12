#!/usr/bin/env python3
"""
Uzum vector tile'larini lokal nusxalashtirish.

Strategiya:
- delivery_points.geojson dan barcha PVZ koordinatalarini olamiz
- Har bir PVZ atrofida ~5 km radius hududni qoplaydigan tile'larni hisoblaymiz
- z=8 dan z=14 gacha (mahalla darajasidan butun shahargacha)
- Har bir unikal tile'ni Uzum API'sidan yuklab olamiz
- data/tiles/{z}/{x}/{y}.pbf formatda saqlaymiz

Bu Uzum API yopilib qolsa ham, lokal nusxa ishlab turishini ta'minlaydi.
"""

import json
import math
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import urllib.request
import urllib.error

# Sozlamalar
PROJECT_ROOT = Path(__file__).parent.parent
GEOJSON_PATH = PROJECT_ROOT / "data" / "uzum-delivery-points.geojson"
TILES_DIR = PROJECT_ROOT / "data" / "tiles"
API_BASE = "https://api-wms.uzum.uz/franchise/api/v1/map/locations"

# Zoom darajalari
MIN_ZOOM = 8   # Davlat darajasi
MAX_ZOOM = 14  # Mahalla darajasi (yaxshi yaqinlashish)

# PVZ atrofidagi tile bufer (har bir PVZ uchun shu radius'ga tile qo'shamiz)
BUFFER_TILES = 1  # 1 = 3x3 grid, 2 = 5x5 grid, ...

# Parallel yuklash
MAX_WORKERS = 12
TIMEOUT = 15

# Statistika
stats = {
    "downloaded": 0,
    "skipped": 0,
    "errors": 0,
    "empty": 0,
    "total_bytes": 0
}


def lng_to_tile_x(lng, z):
    return int((lng + 180.0) / 360.0 * (1 << z))


def lat_to_tile_y(lat, z):
    rad = math.radians(lat)
    return int((1.0 - math.log(math.tan(rad) + 1.0 / math.cos(rad)) / math.pi) / 2.0 * (1 << z))


def collect_unique_tiles():
    """Barcha PVZ atrofidagi unikal tile koordinatalarini yig'amiz."""
    with open(GEOJSON_PATH, encoding="utf-8") as f:
        data = json.load(f)
    points = [(f["geometry"]["coordinates"][1],  # lat
               f["geometry"]["coordinates"][0])  # lng
              for f in data["features"]]
    print(f"📍 PVZ ro'yxati: {len(points)} ta nuqta")

    # Bounding box
    lats = [p[0] for p in points]
    lngs = [p[1] for p in points]
    print(f"   BBox: lng [{min(lngs):.2f} .. {max(lngs):.2f}], lat [{min(lats):.2f} .. {max(lats):.2f}]")

    tiles_by_zoom = {}
    for z in range(MIN_ZOOM, MAX_ZOOM + 1):
        tiles = set()
        for lat, lng in points:
            cx = lng_to_tile_x(lng, z)
            cy = lat_to_tile_y(lat, z)
            for dx in range(-BUFFER_TILES, BUFFER_TILES + 1):
                for dy in range(-BUFFER_TILES, BUFFER_TILES + 1):
                    tiles.add((cx + dx, cy + dy))
        tiles_by_zoom[z] = tiles
        print(f"   z={z}: {len(tiles)} ta tile")

    total = sum(len(t) for t in tiles_by_zoom.values())
    print(f"\n📦 JAMI: {total} ta tile yuklanadi")
    return tiles_by_zoom


def download_tile(z, x, y):
    """Bir tile yuklab olish va saqlash. Return: ('ok', bytes), ('skip', None), ('err', str)."""
    tile_dir = TILES_DIR / str(z) / str(x)
    tile_path = tile_dir / f"{y}.pbf"

    if tile_path.exists():
        stats["skipped"] += 1
        return ('skip', None)

    url = f"{API_BASE}/{z}/{x}/{y}"
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (uzum-pvz-checker-cache)",
            "Accept": "application/x-protobuf,*/*"
        })
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            data = resp.read()
        # Bo'sh tile bo'lsa ham saqlamaymiz (joy tejash)
        if len(data) == 0:
            stats["empty"] += 1
            return ('empty', None)
        tile_dir.mkdir(parents=True, exist_ok=True)
        tile_path.write_bytes(data)
        stats["downloaded"] += 1
        stats["total_bytes"] += len(data)
        return ('ok', len(data))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            stats["empty"] += 1
            return ('empty', None)
        stats["errors"] += 1
        return ('err', f"{e.code}")
    except Exception as e:
        stats["errors"] += 1
        return ('err', str(e)[:50])


def main():
    print("=" * 60)
    print("🚀 Uzum MVT tile cache - lokal nusxalashtirish")
    print("=" * 60)

    if not GEOJSON_PATH.exists():
        print(f"❌ Topilmadi: {GEOJSON_PATH}")
        sys.exit(1)

    TILES_DIR.mkdir(parents=True, exist_ok=True)

    tiles_by_zoom = collect_unique_tiles()
    total_tiles = sum(len(t) for t in tiles_by_zoom.values())

    print(f"\n⏬ Yuklash boshlandi ({MAX_WORKERS} parallel)...")
    start = time.time()
    completed = 0
    last_report = 0

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = []
        for z in sorted(tiles_by_zoom.keys()):
            for x, y in tiles_by_zoom[z]:
                if x < 0 or y < 0 or x >= (1 << z) or y >= (1 << z):
                    continue
                futures.append(executor.submit(download_tile, z, x, y))

        for future in as_completed(futures):
            completed += 1
            if completed - last_report >= 100 or completed == len(futures):
                elapsed = time.time() - start
                pct = completed / len(futures) * 100
                rate = completed / max(elapsed, 0.1)
                eta = (len(futures) - completed) / max(rate, 0.1)
                mb = stats["total_bytes"] / 1024 / 1024
                print(f"   [{completed}/{len(futures)}] {pct:.1f}% • "
                      f"OK:{stats['downloaded']} Skip:{stats['skipped']} "
                      f"Empty:{stats['empty']} Err:{stats['errors']} • "
                      f"{mb:.1f} MB • {rate:.0f}/s • ETA {eta:.0f}s")
                last_report = completed

    elapsed = time.time() - start
    print("\n" + "=" * 60)
    print(f"✅ TUGADI! {elapsed:.0f} sek")
    print(f"   Yuklab olindi:  {stats['downloaded']}")
    print(f"   O'tkazib yuborildi (mavjud): {stats['skipped']}")
    print(f"   Bo'sh/404:      {stats['empty']}")
    print(f"   Xatolar:        {stats['errors']}")
    print(f"   Jami hajm:      {stats['total_bytes'] / 1024 / 1024:.1f} MB")
    print(f"   Tile papka:     {TILES_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
