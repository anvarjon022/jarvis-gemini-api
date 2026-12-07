# JARVIS GEMINI API · Dastlabki loyiha auditi

2026-12-06 · Windows · Python 3.12.10 · Git bazasi `87ae1c6`. Tekshiruv avvaldan o‘zgartirilgan ishchi nusxada o‘tdi. Natijalar faqat shu nusxaga tegishli.

**Birinchi ustuvorlik — natija ishonchliligi.** Bir xil sinovda amal `None`, plagin bo‘sh satr qaytardi. Ikkala registr ham `Done.` dedi. Foydalanuvchi vazifa bajarilgan deb o‘ylashi yoki uni takrorlashi mumkin. Bu boshqa xatolar ham aynan shu sababdan yuz berganini isbotlamaydi.

## Hozirgi tizim

| Qism | Kuzatilgan holat | Tekshirilishi zarur |
|---|---|---|
| Ish stoli | `ui.py` va `gui/window.py` Qt asosiy oqimida. `main.py` fon oqimida asyncio seansini boshqaradi. `gui/standby.py` Windows uyg‘otish so‘zini mahalliy taniydi. | Sovuq start, tarmoq uzilishi, mikrofon almashishi, o‘zbekcha talaffuz |
| AI | `core/gemini.py` vaqt chegarasi va model almashtirishni, `providers/` OpenAI formatidagi xizmatlar, Whisper va TTS yo‘llarini beradi. | Har provayder bo‘yicha jonli sinov, yo‘naltirish narxi va maxfiylik qoidalari |
| Amallar | `core/action_loader.py` orqali 20 amal topildi. `plugins/` ichida shablon bor. `core/outcome.py` natija holatlarini ajratadi. | Natija dalillari, operatsiya bo‘yicha ruxsat, plagin manbasi |
| Fon vazifalari | `core/tasks/engine.py` odatda 2 parallel ish, tiklash, bekor qilish, yo‘nalishni o‘zgartirish va hisobotni qo‘llaydi. `core/routines/` jadvalni yuritadi. | Takror bajarishdan himoya, bog‘liqlik, ustuvorlik, xatolar navbati |
| Agentlar | `agents/general.md`, `agents/researcher.md` va `core/tasks/agents.py` mavjud. `actions/dev_agent.py` alohida amal. | 14 rol uchun vosita va xotira chegaralari, vaqt va xarajat limiti |
| Ma’lumot | `memory/memory_manager.py`, `core/tasks/store.py`, `core/routines/engine.py` va `core/cloud.py` faylli holatni boshqaradi. Asosiy Python kodida SQL migratsiyalari aniqlanmadi. | Yozishdagi to‘qnashuvlar, maxfiylik, saqlash muddati, tiklash |
| Boshqaruv | `dashboard/server.py` FastAPI va WebSocket, `dashboard/static/` veb-mijoz. `core/cloud.py` server va Telegram yo‘llarini ham saqlaydi. | Qurilma vakolati, bekor qilish, Telegram va serverni alohida sinash |
| Til | `locales/en.json` mavjud. Ovoz va interfeys tarjimasi alohida masalalar. | O‘zbekcha va ruscha to‘liq interfeys, uch tilda ovoz sinovi |

## Topilmalar va ustuvorlik

| ID | Dalil va ta’sir | Qaror |
|---|---|---|
| F01 · yuqori | Dastlab 10 ta `or "Done."` satri topildi. Registrlarda takrorlandi. Ikki marta yuborish xavfi bor. | Bo‘sh natija `unverified` bo‘lishi va callback bir marta ishlashi regressiya sinovida tekshirildi. |
| F02 · yuqori | `main.py` vosita argumentlari va javob boshini konsolga chiqaradi. `actions/youtube_video.py` ham parametrlarni chiqaradi. | Maxfiy sinov belgisi bilan barcha loglarni tekshirish va qiymatlarni yashirish |
| F03 · yuqori | `dashboard/server.py` yoqilganda barcha interfeyslarda 8001 portni tinglaydi. URL orqali token yoki kalit qabul qiluvchi yo‘llar bor. | [Xavfsizlik rejasi](SECURITY.md) bo‘yicha izolatsiyalangan test |
| F04 · yuqori | `core/confirm.py` tasdiqlash beradi. Barcha kirish yo‘llari bitta ruxsat tekshiruvidan o‘tishi isbotlanmagan. | Har bir amal va kelib chiqish kanali bo‘yicha matritsa |
| F05 · o‘rta | `main.py` ichida ovoz, model, vosita, qayta ulanish va monitoring jamlangan. `core/cloud.py` ham bir nechta vazifani bajaradi. | Avval umumiy natija va ruxsat qoidalarini ajratish |
| F06 · o‘rta | `providers/_tests.py` dagi panel testi haqiqiy sozlamaga yozib, uni tiklaydi. | Faqat alohida nusxada ishlatish |
| F07 · o‘rta | `main.py` vosita javobini kutadi. Sekin vosita audio qabulini kechiktirishi mumkin. | Sun’iy sekin vosita, uzilish va bekor qilish bilan o‘lchash |

## O‘lchovlar va cheklovlar

- Dastlabki 130 Python fayli kompilyatsiya tekshiruvidan o‘tdi. `python -m pip check` mos kelmaydigan bog‘liqlik topmadi. Bu zaifliklar skaneri yoki qamrov foizi emas.
- 20 amal ro‘yxatga olindi. Tizim resurslari kutish va ovoz rejimida alohida o‘lchanadi.
- Yuk sinovlari kutish, jonli ovoz va ikkita parallel vazifada 30 martadan o‘tkaziladi. P50/P95 kechikish, eng yuqori RAM, xato ulushi va token sarfi alohida yoziladi.
- Barcha fayllar satrma-satr ko‘rilmadi. Jonli tashqi tizimlar, hujum sinovlari, GPU, to‘liq qamrov va avariyadan tiklash tekshirilmagan. Hech qanday tashqi tizimga ruxsat deb qaralmaydi.

[Arxitektura va ma’lumotlar](ARCHITECTURE.md) · [Bosqichlar va qabul mezonlari](ROADMAP.md) · [Ish holati](IMPLEMENTATION_STATUS.md)
