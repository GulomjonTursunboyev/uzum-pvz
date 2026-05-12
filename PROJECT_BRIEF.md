# Uzum PVZ Checker - Loyiha brief

## Loyiha haqida

Bu **Uzum Market PVZ (tarqatish punkti) ochish uchun joy tekshirish ilovasi**. Foydalanuvchi (men - Gulomboy) Toshkent shahri bo'ylab yurib, "ijaraga joy bor" yozuvini ko'rganda, ilovani ochib **tezda tekshirib ko'radi**: bu joyda Uzum PVZ ochish mumkinmi yoki yo'q.

## Mening kontekstim

- Men XILQAT MCHJ kompaniyasini boshqaruvchi tadbirkormanman
- Allaqachon bitta Uzum Market PVZ franshizam bor (tajribam mavjud)
- Yangi PVZ ochishni rejalashtirayapman
- Joylashuv: Toshkent shahri, Olmazor tumani (Beruniy metro yaqini)

## Asosiy talab

### Uzum Market PVZ qoidasi:
**Yangi PVZ ochish uchun eng yaqin mavjud Uzum PVZ kamida 2 km uzoq bo'lishi kerak.**

### Foydalanuvchi senariysi:
1. Men ko'chada yuribman
2. "Ijaraga joy" yozuvini ko'raman
3. Telefonimda ilovani ochaman
4. **GPS avtomatik joylashuvni aniqlaydi**
5. Ilova darhol ko'rsatadi:
   - ✅ Yashil: "Ochish mumkin" (Uzum >= 2km)
   - 🟡 Sariq: "Chegarada" (1.5-2km)
   - ❌ Qizil: "Ochib bo'lmaydi" (< 1.5km)
6. Atrofda nima borligini ko'rsatadi (yaqindagi 3 ta Uzum, raqobatchilar)

## Texnik talablar

### Asosiy xususiyatlar (MVP):
1. **GPS orqali joylashuvni aniqlash** (HTML5 Geolocation API)
2. **Real vaqtda masofa hisoblash** (Haversine formula)
3. **Interaktiv xarita** (Leaflet.js + OpenStreetMap, BEPUL)
4. **Manual koordinata kiritish** (agar GPS yo'q bo'lsa)
5. **2 km radius doirasi** xaritada vizual ko'rsatish
6. **Offline ishlash** (PWA - service worker)

### Qo'shimcha xususiyatlar (keyingi bosqich):
- Telegram bot integratsiya
- Joyni saqlash (favorites)
- Telefon raqamga eslatma yuborish (Uzum'ga ariza)
- Boshqa shaharlar (Namangan, Samarqand, Buxoro)
- Real ijara narxlarini ko'rsatish (OLX API)
- Surat yuklash (joy fotosi)

## Texnologiya stack

**Frontend** (oddiy va tez):
- HTML + CSS + Vanilla JS (yoki React agar xohlaysiz)
- Leaflet.js - xarita uchun (BEPUL, Yandex/Google emas)
- OpenStreetMap - tile manbai (BEPUL)
- PWA (offline ishlash uchun)

**Backend** (oddiy):
- JSON fayl (boshlanishi uchun yetarli)
- Keyinroq: Supabase yoki PostgreSQL

**Hosting**:
- Vercel yoki Netlify (BEPUL)
- Custom domain qo'shish mumkin: pvz.xilqat.uz

## Ma'lumotlar bazasi

Sizga `uzum-pvz-data.json` faylini beryapman. Unda:

- **64 ta Uzum PVZ** Toshkent bo'ylab (koordinata + tuman + reyting)
- **16 ta raqobatchi** (Wildberries, Ozon)
- **Uzum qoidalari** (radius, maydon, hujjatlar)
- **Komissiya stavkalari** (kafolat, foiz)

## Dizayn yo'nalishi

**Tone**: Tadbirkor uchun jiddiy lekin foydalanish oson
**Color palette**: Uzum'ning korporativ ranglari
- Asosiy: Binafsha (#6B2C91)
- Aksent: Pushti (#FF6B9D)
- Yashil (ruxsat): #00C896
- Qizil (taqiq): #FF3B5C
- Sariq (chegara): #FFC845

**Font**: 
- Headers: Manrope (zamonaviy, professional)
- Body: System fonts (tez yuklanish)
- Monospace: JetBrains Mono (koordinata uchun)

**UX**: Mobile-first, 480px max-width, katta tugmalar, oson o'qish

## Foydalanish jarayoni

```
1. Foydalanuvchi ilovaga kiradi
   ↓
2. "GPS yoqish" tugmasi bosadi
   ↓
3. Telefon ruxsat so'raydi - foydalanuvchi tasdiqlaydi
   ↓
4. GPS koordinatani oladi
   ↓
5. Ilova 64 ta Uzum PVZ bilan masofa hisoblaydi (Haversine)
   ↓
6. Eng yaqin Uzum'gacha masofani aniqlaydi
   ↓
7. Natijani ko'rsatadi:
   - Yashil/Sariq/Qizil status
   - Aniq masofa (km)
   - Eng yaqin 3 ta Uzum
   - Atrofdagi raqobatchilar
   - Xaritada 2km radius doirasi
   ↓
8. Agar yashil bo'lsa - "Ariza topshirish" tugmasi
   (https://promo.uzum.uz/ru/promo/pvz ga link)
```

## Qachon ishga tushirish

**1-hafta**: MVP (faqat Toshkent, asosiy funksiyalar)
**2-hafta**: PWA, offline, dizayn yaxshilash
**3-4-hafta**: Boshqa shaharlar (Namangan, Samarqand)
**1-oy**: Telegram bot, Supabase backend
**2-oy**: Real ijara narxlari (OLX scraping), kommunal infratuzilma ma'lumotlari

## Loyiha nomi

**UzumCheck** yoki **PVZ Joy Topuvchi** yoki **HALOS PVZ Module**

(Sening HALOS loyihangga kichik modul sifatida ham qo'shish mumkin - "Tadbirkor uchun joy tahlili")

## Boshlash buyrug'i Claude Code uchun

```
Men Uzum Market PVZ ochish uchun joy tekshirish ilovasi yaratmoqchiman.
Loyiha brief: PROJECT_BRIEF.md
Ma'lumotlar: uzum-pvz-data.json (64 ta Uzum + 16 ta raqobatchi)

Quyidagilarni yarat:
1. Mobile-first responsive web app (HTML/CSS/JS)
2. GPS orqali real vaqtda joylashuvni aniqlash
3. Leaflet.js xarita + OpenStreetMap (BEPUL)
4. 2km radius qoidasi bo'yicha tekshirish
5. PWA (offline ishlash)
6. Uzum brand identity (binafsha+pushti)

Boshlang'ich: index.html + style.css + app.js
Birinchi qadam - JSON ma'lumotlarni o'qib, GPS olib, masofani ko'rsatish.
```

## Eslatmalar

- API kalit kerak emas (Leaflet + OSM bepul)
- Agar Yandex Maps ishlatsangiz - kalit kerak (https://yandex.com/dev/maps/)
- Offline ishlash uchun PWA manifest va service worker
- Geolocation HTTPS ishlasa ham, localhost'da ham ishlaydi

## Keyingi qadamlar

1. Claude Code'da loyihani ochish
2. PROJECT_BRIEF.md va uzum-pvz-data.json ni qo'shish
3. "Mana brief, MVP'ni yarat" deb buyruq berish
4. Bir necha iteratsiya bilan yaxshilash
5. Vercel'ga deploy qilish
6. Domain qo'shish (xohlasangiz)
