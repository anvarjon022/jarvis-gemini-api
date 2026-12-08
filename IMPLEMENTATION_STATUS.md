# JARVIS GEMINI API · Ish holati

Yangilangan sana 2026-12-08.

| Ish | Holat | Dalil yoki keyingi mezon |
|---|---|---|
| Dastlabki audit va arxitektura | Verified | Fayl xaritasi, Python va dependency tekshiruvi, 20 ta desktop amal |
| Reja, xavfsizlik va ma’lumotlar modeli | Implemented | 7 bosqich, qabul mezonlari, ERD va xavflar reestri hujjatlarda |
| F01 · Bo‘sh vosita javobi | Verified | `None`, bo‘sh, faqat bo‘shliq yoki matn bo‘lmagan javob `unverified` bo‘ladi. Sinov callback faqat bir marta ishlaganini ham tekshiradi. |
| F02 · Maxfiy qiymatlarni logdan chiqarish | In Progress | Desktop va server vosita chaqiruvlarining umumiy loglaridan parametrlar, desktop natija logidan javob matni olib tashlandi. Vositalarning ichki loglari va xato yo‘llari alohida tekshiriladi. |
| F03–F04 · Panel va ruxsatlar | Planned | Port, token, qurilma va origin bo‘yicha salbiy testlar |
| Ovoz, kamera, ekran, ob-havo | Implemented | Mavjud funksiyalar. Qurilma va uzilish sinovlari Foundation regressiya ro‘yxatida. |
| Providerni yo‘naltirish va budjet | Planned | Mavjud fallback asosida yagona hisob va siyosat |
| Xotira, RAG va ma’lumotlar ko‘chishi | Planned | Ma’lumot chegaralari, o‘chirish va zaxira sinovi |
| Agentlar, navbat, workflow va monitoring | Planned | Tasdiq → bajarish → tekshirish oqimi |
| Tashqi tizimlar va production pilot | Planned | Sinov muhiti, autentifikatsiya, integratsiya ruxsati va yuk sinovi |

`Implemented` — kod yoki hujjat bor. `Tested` — tegishli sinov bajarilgan. `Verified` — ko‘rsatilgan qabul dalili tekshirilgan. `Blocked` holatida aniq sabab shu jadvalga yoziladi.

- Ma’lumotlar sxemasiga o‘zgarish kiritilmadi.
- Audit o‘lchovlari va qamrovi [PROJECT_AUDIT.md](PROJECT_AUDIT.md) da.
- Qabul tartibi [ROADMAP.md](ROADMAP.md) da.

## Foundation · Birinchi tuzatish

- [`core/outcome.py`](core/outcome.py) bo‘sh natijani `unverified` qiladi. Mavjud hisobot matni o‘z holicha o‘tadi.
- [`main.py`](main.py), [`core/action_loader.py`](core/action_loader.py), [`core/plugin_loader.py`](core/plugin_loader.py), [`core/tasks/tools.py`](core/tasks/tools.py) va [`core/cloud.py`](core/cloud.py) shu qoidadan foydalanadi. Veb-qidiruvda tasdiqlanmagan natija kontent panelini to‘ldirmaydi.
- [`core/confirm.py`](core/confirm.py) va [`actions/youtube_video.py`](actions/youtube_video.py) ham bo‘sh callback javobini tasdiqlanmagan deb qaytaradi.
- [`tools/test_tool_outcomes.py`](tools/test_tool_outcomes.py) va [`tools/test_weather.py`](tools/test_weather.py) birga 13 ta testdan o‘tdi. Sintetik vositalar va mock ulanishlar ishlatildi. Yangilangan seansda jonli Gemini, Telegram va ovoz sinovi alohida bajariladi.
- Windows oynasi bo‘yicha [`tools/smoke_window_control.py`](tools/smoke_window_control.py) alohida ishga tushirilganda barcha tekshiruvlardan o‘tdi. Bu mustaqil Windows sinovi. Oddiy testlar uchun `python -m unittest discover -s tools` buyrug‘ini ishlating. 131 Python fayli kompilyatsiyadan o‘tdi, `pip check` bog‘liqliklarda nomuvofiqlik topmadi.
- Natija tekshiruvida tarmoq, qayta urinish yoki qo‘shimcha model so‘rovi yo‘q. Alohida yuk sinovi rejalangan.
- F02 davomida vositalarning ichki loglari, xato tafsilotlari va request_id tekshiriladi. Desktop va serverning umumiy vosita loglari sintetik maxfiy matn bilan sinovdan o‘tdi.
