# 🍇 Uzum PVZ Checker

> O'zbekistonda Uzum Market topshirish punkti (PVZ) ochish uchun joy tekshirish ilovasi

[![Made with MapLibre](https://img.shields.io/badge/MapLibre%20GL-4.7-blue)](https://maplibre.org/)
[![Powered by 2GIS](https://img.shields.io/badge/Map-2GIS-orange)](https://2gis.uz/)
[![PWA](https://img.shields.io/badge/PWA-Ready-success)](https://web.dev/progressive-web-apps/)

## ✨ Funksiyalar

- 🗺️ **Uchta xarita** — 2GIS (mahalliy), OpenStreetMap, Sun'iy yo'ldosh
- 📍 **GPS aniqlash** — hozirgi joyni real vaqtda
- 🟢 **Yashil zonalar** — Uzum rasmiy "Tavsiya etamiz" hududlari (MVT vector tiles)
- ⬜ **Kulrang zonalar** — "Ochib bo'lmaydi" zonalar
- 🟣 **1072 ta mavjud Uzum PVZ** — Uzum API'sidan to'liq ro'yxat
- 🏪 **Raqobatchilar** — Wildberries, Ozon markerlari
- 🔍 **Manzil qidirish** — butun O'zbekiston bo'ylab (Nominatim)
- 🤖 **AI tahlil** — har joy uchun biznes baholash (Pollinations.ai bepul)
- ⭐ **Saqlangan joylar** — favorites + localStorage
- 🔔 **Yangi PVZ eslatma** — har 6 soatda tekshirish + push notifications
- 📱 **PWA** — telefonga "Add to Home Screen" + offline rejim
- 💾 **8634 ta lokal tile** — Uzum API yopilsa ham ishlaydi (4 MB cache)

## 🚀 Tezkor boshlash

### Localda ishga tushirish

```bash
git clone https://github.com/<your-user>/uzum-pvz-checker.git
cd uzum-pvz-checker
python -m http.server 5180
```

Brauzerda oching: <http://localhost:5180>

### GitHub Pages bilan deploy (BEPUL, doimiy URL)

1. Repo Settings → Pages
2. Source: `main` / `(root)`
3. Save → bir necha daqiqada `https://<user>.github.io/uzum-pvz-checker/` URL paydo bo'ladi

### Boshqa deploy variantlari

```bash
# Netlify Drop (drag-drop)
# https://app.netlify.com/drop ga shu papkani sudrang

# yoki Vercel
npx vercel --prod
```

### APK yaratish

1. Deploy qiling (yuqorida)
2. <https://www.pwabuilder.com> ga URL'ni kiriting
3. "Package for Stores" → Android → Download APK

## 📊 Texnologiya stack

- **MapLibre GL JS 4.7** — xarita
- **2GIS raster tiles** — asosiy fon (Toshkent metrosi, mahalla)
- **Uzum MVT vector tiles** — hex zonalar (rasmiy)
- **Nominatim API** — manzil qidirish
- **Pollinations.ai** — AI tahlil (bepul, kalitsiz)
- **Service Worker** — offline + push + periodic sync
- **Vanilla JS** — framework-siz

## 📁 Loyiha tuzilishi

```
pvz/
├── index.html              # Asosiy ilova
├── manifest.json           # PWA manifest
├── service-worker.js       # Offline + push
├── icons/                  # PWA ikonlar
├── data/
│   ├── uzum-delivery-points.geojson  # 1072 PVZ
│   ├── uzum-pvz-data.json            # Eski + raqobatchilar
│   └── tiles/{z}/{x}/{y}.pbf         # 8634 MVT tile
├── scripts/
│   ├── download_tiles.py             # Tile cache yangilash
│   ├── decompress_tiles.py           # gzip → raw
│   └── make_icons.py                 # PWA ikonlar
├── netlify.toml
├── vercel.json
├── INSTALL.md              # Telefonga o'rnatish
└── README.md               # Shu fayl
```

## 🔄 Ma'lumotlarni yangilash

```bash
# 1) Yangi PVZ ro'yxati
curl https://api-wms.uzum.uz/franchise/api/v1/map/delivery_points \
  -o data/uzum-delivery-points.geojson

# 2) Yangi MVT tile cache
python scripts/download_tiles.py
python scripts/decompress_tiles.py
```

## ⚖️ Litsenziya va ma'lumot manbai

- **Kod**: MIT
- **2GIS xarita**: © 2GIS (foydalanish shartlarini tekshiring)
- **Uzum ma'lumoti**: © Uzum Market — bu loyiha rasmiy emas, faqat ta'limiy/shaxsiy foydalanish uchun
- **OpenStreetMap**: © OSM contributors

## 🤝 Hissa qo'shish

Pull request'lar mamnuniyat bilan kutiladi.

---

<p align="center">🍇 Ushbu loyiha O'zbekiston tadbirkorlari uchun yaratilgan</p>
