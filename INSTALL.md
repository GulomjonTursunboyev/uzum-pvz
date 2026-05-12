# 📱 Telefonga oʻrnatish - YOʻRIQNOMA

## 🟢 OSON YOʻL — PWA (5 daqiqa, APK kerak emas)

### 1-qadam: Loyihani onlayn joylashtirish

#### Variant A: Netlify Drop (eng oson — drag & drop)

1. Brauzerda oching: <https://app.netlify.com/drop>
2. **`pvz/` papkasini** brauzer oynasiga **sudrab tashlang**
3. 30 soniyadan keyin URL koʻrinadi (masalan: `https://random-name.netlify.app`)
4. **Bu URL'ni saqlab qoʻying** — keyin telefonda ochasiz

#### Variant B: Vercel CLI (terminal orqali, doimiy)

```bash
cd "C:/Users/ANUBIS PC/Desktop/pvz"
npx vercel --prod
```

- Birinchi marta — email yoki GitHub bilan kiring (brauzer ochiladi)
- Loyihaning nomi soʻraladi: `uzum-pvz-checker`
- 1-2 daqiqada `https://uzum-pvz-checker.vercel.app` koʻrinadi

### 2-qadam: Telefonda ochish + oʻrnatish

1. Android telefon → **Chrome** brauzerini oching
2. URL'ni kiriting (Netlify yoki Vercel)
3. Saytni 5-10 sekund kuting (tile'lar yuklanadi)
4. Chrome menyusi (3 nuqta) → **"Add to Home screen"** / **"Install app"**
5. ✅ Ekraningizda **Uzum PVZ Checker** ikonkasi paydo boʻladi!
6. Bosib oching — toʻla ekran, oddiy ilova kabi ishlaydi

**Foydasi:** GPS ishlaydi, offline ham ishlaydi (Service Worker), 12 MB lokal tile cache.

---

## 🟣 PROFESSIONAL YOʻL — Real APK fayl (15 daqiqa)

PWABuilder.com sizning sayt URL'idan toʻliq Android APK yaratadi.

### 1-qadam: PWA deploy qiling (yuqorida koʻrsatilgan)

### 2-qadam: PWABuilder bilan APK yaratish

1. <https://www.pwabuilder.com> ga kiring
2. Yuqoridagi maydonga **PWA URL** ni kiriting (Netlify/Vercel link)
3. **"Start"** tugmasini bosing — sayt tahlil qilinadi
4. **"Package For Stores"** → **"Android"** tugmasini bosing
5. **Package options:**
   - Package ID: `uz.uzum.pvz_checker`
   - App name: `Uzum PVZ Checker`
   - Display mode: `standalone`
6. **"Download Package"** → ZIP fayl yuklanadi

### 3-qadam: APK ni telefonga oʻrnatish

1. ZIP ichida 2 ta fayl: `unsigned.apk` va `signed.apk`
2. **`signed.apk`** ni telefoningizga uzating (Telegram, Bluetooth, USB)
3. Telefonda fayl menejer ochib bosing
4. Android: **"Install"** — agar "Unknown sources" soʻrasa, ruxsat bering
5. ✅ Ilova ekranda!

### 4-qadam: (ixtiyoriy) Google Play'ga joylashtirish

PWABuilder ZIP ichida `assetlinks.json` fayli bor. Bu Trusted Web Activity (TWA) — Google Play standartiga toʻla mos.

- Google Play Console hisob (₿ 25 USD bir martalik)
- ZIP'dagi **`app-release-bundle.aab`** ni Console'ga yuklang
- 1-2 kunda tasdiqlanadi

---

## 🛡️ TWA (Trusted Web Activity) MUHIM!

APK ichidagi `app/src/main/res/values/strings.xml` faylida `asset_statements` koʻrasiz. Bu sizning saytingizga ulanadigan ishonch sertifikati.

Toʻgʻri ishlashi uchun saytingizning root'iga `.well-known/assetlinks.json` faylini joylash kerak. PWABuilder yoʻriqnomasi koʻrsatadi.

---

## ❓ KOʻP UCHRAYDIGAN MUAMMOLAR

### GPS ishlamayapti
- HTTPS URL kerak (http: ishlamaydi)
- Telefon Sozlamalari → Ilovalar → Chrome → Joylashuv ruxsati

### Xarita yuklamayapti
- Internet borligini tekshiring
- Brauzer kesh tozalang
- 12 MB tile yuklanguncha kuting

### "Add to Home Screen" topilmaydi
- Chrome'ni eng yangi versiyaga yangilang
- Sayt HTTPS boʻlsin
- Service Worker ishlab turganini tekshiring

---

## 📦 LOYIHA HAJMI

| Fayl turi | Hajm |
|---|---|
| HTML/CSS/JS | ~40 KB |
| MapLibre + libs (CDN) | ~500 KB |
| 1072 Uzum PVZ (JSON) | 105 KB |
| 8634 Vector tiles (.pbf) | 4 MB |
| PWA ikonkalar | ~25 KB |
| **Jami yuklanish** | **~5 MB** (birinchi safar) |

Keyingi safar — Service Worker cache'dan, ~0 KB internet.
