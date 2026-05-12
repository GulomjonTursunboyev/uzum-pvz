#!/usr/bin/env python3
"""
Tile fayllarini gzip dan decompresslash.
Uzum API gzip bilan jonatadi, har qanday static server bilan ishlasin uchun.
"""
import gzip
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

TILES_DIR = Path(__file__).parent.parent / "data" / "tiles"

count = 0
total_before = 0
total_after = 0
errors = 0

for pbf in TILES_DIR.rglob("*.pbf"):
    try:
        raw = pbf.read_bytes()
        total_before += len(raw)
        # gzip magic bytes: 1f 8b
        if raw[:2] == b'\x1f\x8b':
            decompressed = gzip.decompress(raw)
            pbf.write_bytes(decompressed)
            total_after += len(decompressed)
            count += 1
        else:
            total_after += len(raw)
    except Exception as e:
        errors += 1
        print(f"Xato {pbf.name}: {e}")

print(f"✅ Decompress qilindi: {count} ta tile")
print(f"   Xatolar: {errors}")
print(f"   Hajm: {total_before/1024/1024:.1f} MB → {total_after/1024/1024:.1f} MB")
