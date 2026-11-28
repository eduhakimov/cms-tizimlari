# -*- coding: utf-8 -*-
# «CMS tizimlari» darsligi sozlamalari (temalar.py yaratgan; qo‘lda tahrirlash mumkin)
PREFIKS = 'cm'
PROG = 'cms'
LOGO = '▦'
KICKER = 'Kontentni boshqarish tizimlari'
CHIP = '<span class="chip">:ik-pazl: <b>Sayt konstruktori</b> · simulyatorlar</span>'
RANG = '#FBF9F4'
TEMA_STANDART = 'light'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">'
HERO_MATN = 'Sayt yaratish uchun dasturchi bo‘lish shart emas — CMS bilan sahifa, menyu, mavzu va plaginlarni bloklardan yig‘asiz. Har bir darsda admin panel simulyatorlari va real loyihalar.'
TAVSIF = 'Kontentni boshqarish tizimlarini (CMS) admin panel simulyatorlari bilan o‘rgatuvchi darslik.'
XUSUSIYATLAR = [
    (':ik-oyin:', 'Interaktiv tajriba', 'Har bir darsda simulyator va vidjetlar: sinab ko‘rib, o‘zgartirib o‘rganasiz.'),
    (':ik-tekshir:', 'Darhol tekshiruv', 'Testlar va topshiriqlar natijasi shu zahoti ko‘rinadi, xatolar tushuntiriladi.'),
    (':ik-tez:', 'Qisqa va aniq', 'Mavzu kichik bloklarga bo‘lingan: hayotiy misol, tushuntirish, mashq.'),
    (':ik-royxat:', 'Fan dasturiga mos', 'Dars nomlari va rejalari tasdiqlangan fan dasturidan so‘zma-so‘z.'),
    (':ik-yuborish:', 'Vazifa topshirish', 'Natijani rasmga olib, Discord’dagi dars postiga yuborasiz.'),
]
MODULLAR = [
    ('Ma’ruza darslari', [('m', i) for i in range(1, 16)]),
    ('Laboratoriya ishlari', [('a', i) for i in range(1, 22)]),
]
USLUB = 'Kreativ agentlik — bloklardan sayt yig‘ish studiyasi'
MASKOT = ''  # emoji o‘rniga tema.css dagi SVG maskot
