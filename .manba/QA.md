# cms-tizimlari — QA jurnali

## Tekshiruv usullari (2026-11-28)
- Avtomatik brauzer sinovi (`sinov_brauzer.py`): har sahifa headless Chrome'da ochildi, har vidjet yechim bilan sinaldi (JS xatolar, test natijalari).
- DOM sinovi (390 px va 1280 px): konsol xatolari, buzuq rasm, target'siz tashqi havola, gorizontal toshish, © va profil havolasi.
- Statik sinov: h2 sarlavhalar fan dasturi rejasi bilan aynan mos, emoji yo‘q, Mustaqil ish bandi `kurs.py` dan aynan.
- `tekshir.py`: barcha Python/SQL yechimlari testlardan o‘tadi.
- Mazmun tekshiruvi: har bir dars to‘liq o‘qildi (fakt, test kalitlari, imlo) — agentlar topdi, men tasdiqlab tuzatdim.

## Umumiy tuzatishlar
- Mobil ekranda yuqori panel toshishi — dvigatelda tuzatildi (asos.css, dvigatel egasi).
- `data-sub="Lugʻat"` (U+02BB) → `Lug‘at` (U+2018) barcha darslarda.
- `<table>` lar `.table-wrap` ichiga olindi (telefonda gorizontal aylantirish).
- Checklist (`ul.checklist`) telefonda toshishi — dvigatel egasiga yuborildi.

## Tuzatilgan nuqsonlar
- a09 (veb-topshiriq 6, telefon raqami): talablar `telTekshir()` ni ota oynadan chaqirgani uchun to‘g‘ri yechim ham 0/3 olardi → `window.telTekshir()`.
- a15 (topshiriq 7): boshlang‘ich kod tutilmagan JS xato (`postlar.forEach is not a function`) chiqarardi → `.catch` bilan #xato ga yoziladi.
- a07: tekshiruv ASCII apostrof talab qilardi, topshiriq matni esa ‘ — endi ikkalasi qabul qilinadi.
- a03: quiz variantidagi `<!-- wp:… -->` ko‘rinmay qolardi → `&lt;!-- wp:… --&gt;`.
- m12: «Oldin (214 bayt)» → «~120 bayt».
- a01: MariaDB 10.5+ → 10.6+ (WordPress talabi).
- a11: «6 ta foydalanuvchi» → «5 ta» (ro‘yxatda 5 ta); a12: pyto va 2-qadam ziddiyati.
## Brauzer: 36/36 sahifa JS xatosiz (tuzatishlardan keyin).
