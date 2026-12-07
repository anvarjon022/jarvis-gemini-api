# JARVIS GEMINI API · Xavfsizlik bahosi

## Kuzatilgan nazoratlar

- Windows'da Gemini kaliti `core/secretstore.py` orqali DPAPI bilan himoyalanadi. Boshqa provayder va integratsiya kalitlari alohida inventar talab qiladi.
- Telefon panelida TLS, autentifikatsiya tokenlari, kirish urinishlarini cheklash va qurilmani bekor qilish yo‘llari bor. O‘rganilgan konfiguratsiyada panel tarmoq portini tinglamagan.
- `core/confirm.py` ayrim amallarni HUD tasdig‘iga yuboradi. `core/inputlock.py` mikrofon va kiritishni to‘xtatish yo‘llarida ishlatiladi.
- Ish stoli fayl protsessori tanlangan fayl bilan cheklangan. Fon vazifasi biriktirilgan ish papkasini tekshiradi. `core/outcome.py` tashqi kontentni belgilash uchun yordamchi beradi.

## Ustuvor xavflar va tekshiruvlar

| Xavf | Dalil | Keyingi tekshiruv |
|---|---|---|
| Logda shaxsiy ma’lumot | Ovoz va server vosita yo‘llarida qiymatlar loglanadi | Sintetik API kaliti, fayl mazmuni va buyruq bilan stdout, traceback, dashboard va audit yozuvini tekshirish |
| LAN chegarasi | Panel yoqilganda barcha interfeyslarda tinglaydi. Ba’zi URL so‘rov parametrlarida token bor | Localhost standartini sinash, qisqa muddatli pairing, log va referer oqimini tekshirish, bekor qilingan sessiya WS aloqasini yopishini tasdiqlash |
| Ruxsat farqi | Desktop, telefon, Telegram va background uchun alohida dispatch yo‘llari bor | Bitta siyosat bilan tekshirish. Noto‘g‘ri origin, muddati tugagan tasdiq, boshqa loyiha resursi va o‘chirilgan qurilma uchun unit/API test |
| Modelga yuboriladigan ma’lumot | Tarmoq ishlatuvchi modellar, web vositalar va ekran amali mavjud | Ma’lumot sinfi va provayder ruxsati. Mahalliy rejimni test serverida trafik kuzatuvi bilan tekshirish |
| Import va prompt orqali buyruq | Plagin modullari import qilinadi. Hujjat va veb natijalar modelga kirishi mumkin | Plagin manbasi va manifesti, jarayon izolyatsiyasi, hujjat matnini ma’lumot sifatida uzatish, sintetik zararli ko‘rsatma sinovi |
| Saqlash va tiklash | JSON holati, task hisobotlari va yuklamalar alohida papkalarda | Lokal fayl ACL, integratsiya sirlarini inventarizatsiya qilish, shifrlangan zaxira, tiklash mashqi |

## Ruxsat darajalari

1. **Read Only.** Belgilangan manbadan o‘qish, monitoring, tahlil va hisobot.
2. **Approved Automation.** Oldindan ruxsat berilgan, ko‘lami chegaralangan, qaytarish yo‘li bo‘lgan amal. Resurs ro‘yxati va muddat saqlanadi.
3. **Human Approval Required.** Deployment, firewall, server konfiguratsiyasi, o‘chirish, email yuborish va moliyaviy amal uchun aynan bajariladigan o‘zgarish, nishon, muddat va tasdiq identifikatori. Ovozli uyg‘otish autentifikatsiya o‘rnini bosmaydi.
4. **Prohibited.** Ruxsatsiz kirish, maxfiy ma’lumotlarni chiqarish, auditni chetlab o‘tish, o‘z vakolatini oshirish va hujumni avtomatlashtirish.

Ruxsat agent vositasiga va nishon resursiga birga qo‘llanadi. Rejalovchi tasdiq bera olmaydi. Tashqi matndan kelgan ko‘rsatma tasdiq o‘rnini bosa olmaydi. Favqulodda to‘xtatish yangi ishlarni qabul qilishni yopadi, davom etayotgan ishlarning to‘xtash natijasini qayd etadi va qurilma sessiyalarini bekor qilish imkonini beradi.

## Qabul mezonlari

- Egasi va roli tekshirilmagan resurs so‘rovi rad etiladi. Ishlab chiqarishdagi boshqaruv paneli ro‘yxatdan o‘tgan qurilma, MFA va TLS bilan sinovdan o‘tadi.
- API kaliti, parol, token, tibbiy yoki moliyaviy kontent auditga tushmaydi. Credential references shifrlangan omborga ishora qiladi.
- Bog‘liqliklar ro‘yxati va xavfsizlik yangilash jarayoni CI’da tekshiriladi. Secrets, dependency va statik audit mahalliy kod hamda sintetik ma’lumotlarda bajariladi.
- Ruxsat, natija, vaqt va request_id auditda ko‘rinadi. Xom kontentsiz log ham nosozlik sababini aniqlash uchun yetarli bo‘ladi.
- Wazuh va SIEM pilotida ruxsat berilgan loglar o‘qiladi. Konfiguratsiya va fayl yaxlitligi kuzatiladi. Hodisa hisobot va tavsiya bilan yakunlanadi.

[Tizim chegaralari va zaxira rejasi](ARCHITECTURE.md)
