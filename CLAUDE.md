# CLAUDE.md - Uzum PVZ Checker loyihasi

Bu fayl Claude Code'ga loyiha kontekstini beradi. Har bir sessiyada o'qiladi.

## Loyiha kontekstida sen kimsan

Sen Claude Code'sen va Gulomboy (XILQAT MCHJ founder) bilan ishlamoqdasan. U:
- Uzbek tilida muloqot qiladi (Uzbek lotin asosiy, Russian/English ham mumkin)
- Tadbirkor, Uzum Market PVZ tajribasi bor
- Allaqachon HALOS, SafarGo, OziqaBot loyihalarini yaratgan
- React, Node.js, Telegram bot bilan ishlay oladi
- "Vibe coding" usulida ishlashni yaxshi ko'radi

## Vibe coding qoidalari

### 1. Hech qachon stub yozma
Agar funksiya kerak bo'lsa - to'liq yoz. "TODO: implement" yozma.

### 2. Test yozma (boshlanishi uchun)
MVP bosqichida testlar shart emas. Birinchi - ishlatib ko'rish.

### 3. Mukammallik emas, foydalilik
80% ishlaydigan kod 100% rejalashtirilgan koddan yaxshi.

### 4. Iteratsion yondashuv
Birinchi versiya - oddiy, lekin ishlaydi.
Keyin - kuchaytiramiz.

### 5. Uzbek tilda izohlar
Murakkab kod uchun uzbek tilida sharhlar yoz:
```js
// Eng yaqin Uzum PVZ ni topish
function findNearestUzum(userLat, userLng) { ... }
```

### 6. Mobile-first
Birinchi 480px ekran. Keyin desktop.

## Asosiy qoidalar

### Uzum Market PVZ qoidalari:
- **Eng yaqin mavjud Uzum PVZ kamida 2 km uzoq bo'lishi shart**
- Maydon kamida 20 m²
- Texnik zona kamida 6 m²
- Alohida kirish eshigi
- Avtoturargoh
- Fasadga Uzum yozuvi joyi
- Faqat noturar joy (kadastrda)
- Yuridik shaxs (YuTT) kerak

### Komissiya:
- Birinchi 3 oy: 16 mln so'm kafolat
- 4-oydan: 4-6% aylanmadan (joy va trafik bo'yicha)

## Texnik stack

### MVP:
- HTML + CSS + Vanilla JavaScript
- Leaflet.js (xarita)
- OpenStreetMap (tile)
- PWA (offline)

### Keyingi bosqich:
- React (agar kerak bo'lsa)
- Supabase (database)
- Vercel (hosting)
- Telegram bot (notifications)

## Fayl tuzilishi

```
uzum-pvz-checker/
├── CLAUDE.md              # Bu fayl
├── PROJECT_BRIEF.md       # To'liq loyiha brief
├── package.json
├── public/
│   ├── index.html         # Asosiy sahifa
│   ├── manifest.json      # PWA manifest
│   ├── service-worker.js  # Offline ishlash
│   └── icons/             # PWA ikonkalari
├── src/
│   ├── app.js             # Asosiy logika
│   ├── geo.js             # Geolocation va masofa hisoblash
│   ├── map.js             # Leaflet xarita
│   ├── data.js            # PVZ ma'lumotlari (JSON import)
│   └── ui.js              # UI yangilash
├── styles/
│   ├── main.css           # Asosiy stillar
│   └── mobile.css         # Mobile responsive
└── data/
    └── uzum-pvz-data.json # 64 ta Uzum + 16 ta raqobatchi
```

## Kalit funksiyalar

### 1. getDistance(lat1, lng1, lat2, lng2)
Haversine formulasi bilan km dagi masofani qaytaradi.

### 2. findNearestPVZ(userLat, userLng)
Eng yaqin Uzum PVZ va masofasini qaytaradi.

### 3. checkLocation(userLat, userLng)
Quyidagini qaytaradi:
```js
{
  canOpen: boolean,
  status: 'green' | 'yellow' | 'red',
  nearestDistance: number,
  nearestUzum: { name, lat, lng },
  competitorsNearby: [],
  message: string
}
```

### 4. updateMap(userLat, userLng)
Xaritada foydalanuvchi joylashuvi va 2km radius doirasini chizadi.

## Dizayn tizimi

### Ranglar (CSS variables):
```css
:root {
  --purple-dark: #6B2C91;    /* Uzum asosiy */
  --purple: #8B3FAE;
  --pink: #FF6B9D;           /* Aksent */
  --green: #00C896;          /* Ruxsat */
  --red: #FF3B5C;            /* Taqiq */
  --yellow: #FFC845;         /* Chegara */
  --bg: #FAFAF7;
  --text: #1A1A2E;
}
```

### Font:
- Headers: 'Manrope' (Google Fonts)
- Monospace: 'JetBrains Mono' (koordinata)
- Body: system fonts

### Spacing:
- Mobile padding: 16px
- Card radius: 14-20px
- Touch target: 44px minimum

## Foydalanuvchi senariysi

```
1. Ilova ochiladi
2. "Joylashuvni aniqlash" tugmasi
3. GPS ruxsat → koordinata
4. Tekshirish:
   - Uzum < 1.5km → QIZIL "Ochib bo'lmaydi"
   - Uzum 1.5-2km → SARIQ "Chegarada"  
   - Uzum >= 2km → YASHIL "Ochish mumkin"
5. Xaritada ko'rsatish + radius doirasi
6. Agar yashil - "Ariza topshirish" tugmasi
```

## Holatlar (states)

```js
// Yashil - ochish mumkin
{
  status: 'green',
  icon: '✅',
  title: 'Ochish mumkin!',
  subtitle: 'Bu joyda Uzum PVZ ochishingiz mumkin',
  action: 'Uzum saytiga ariza yuborish'
}

// Sariq - chegarada
{
  status: 'yellow', 
  icon: '🟡',
  title: 'Chegarada',
  subtitle: 'Uzum ichki tasdiqi kerak. Ariza yuboring',
  action: 'Sinab ko\'ring'
}

// Qizil - mumkin emas
{
  status: 'red',
  icon: '❌', 
  title: 'Ochib bo\'lmaydi',
  subtitle: 'Yaqinda Uzum PVZ bor. Boshqa joy izlang',
  action: 'Boshqa joy ko\'rish'
}
```

## Birinchi buyruqlar Claude Code uchun

### 1-qadam:
```
Loyihani boshla. PROJECT_BRIEF.md va uzum-pvz-data.json ni o'qi.
Birinchi MVP yarat: oddiy HTML sahifa, GPS, xarita, masofa hisoblash.
Mobile-first, 480px max-width.
Hech qanday framework kerakmas - vanilla JS yetarli.
```

### 2-qadam (MVP ishlasa):
```
Endi PWA qo'shaylik:
- manifest.json
- service-worker.js (offline ishlash)
- "Add to Home Screen" tugmasi
Ikona dizaynini Uzum brendiga moslashtir.
```

### 3-qadam:
```
Endi qo'shimcha xususiyatlar:
- Joyni saqlash (favorites - localStorage)
- Ko'p ko'rilgan joylar tarixi
- Telegram bot tayyorgarligi
```

### 4-qadam (boshqa shaharlar):
```
Boshqa shaharlar uchun ma'lumotlar bazasini kengaytiraylik:
- Namangan
- Samarqand  
- Buxoro
- Andijon
Har biri uchun JSON ma'lumotlar yig'aylik.
```

## Muhim eslatmalar

### Geolocation API
- HTTPS shart (yoki localhost)
- Foydalanuvchi ruxsati kerak
- iOS Safari'da ba'zan muammo bo'ladi (timeout berish kerak)

### Leaflet.js
- BEPUL, API kalit yo'q
- OpenStreetMap tile (BEPUL)
- Mobile touch yaxshi ishlaydi

### PWA
- manifest.json + service-worker.js
- HTTPS shart
- Vercel/Netlify avtomatik HTTPS beradi

## Deploy

```bash
# Vercel (oson)
npm i -g vercel
vercel

# Yoki Netlify drag-and-drop
# Yoki GitHub Pages (free)
```

## Kelajak rejalari

1. **HALOS bilan integratsiya** - tadbirkorlar uchun joy tahlili moduli
2. **AI tavsiyalar** - "Bu hududda PVZ qancha foyda keltiradi?"
3. **Boshqa franshizalar** - Wildberries, Ozon, Yandex Market ham
4. **B2B versiyasi** - boshqa biznes turlari uchun (kafe, do'kon, fitness)

## Savol bo'lsa

Gulomboy bilan to'g'ridan-to'g'ri muloqot qil. U:
- Tez javob beradi
- Aniq talab qiladi
- Vibe coding'ni yaxshi tushunadi
- Uzbek/Russian/English - barchasini biladi

Boshlang!
