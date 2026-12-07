# JARVIS GEMINI API · Ishlab chiqish rejasi

Boshlang‘ich yo‘nalish — amaldagi Windows yordamchisida vazifalarni ishonchli bajarish. O‘zbekcha ovoz, ish stolidagi buyruqlar va Farg‘ona ob-havosi regressiya sinovlarida saqlanadi. Ubuntu server yo‘li alohida muhitda sinaladi.

| Bosqich | Ishlar | Qabul mezoni |
|---|---|---|
| 1 · Foundation | Audit, natija tekshiruvi, ruxsat siyosati, log sanitizatsiyasi, Core Engine chegaralari, autentifikatsiya va qurilma sessiyasi. Overview, Chat, Models, Tasks, Approvals, Logs. Amaldagi Gemini va Ollama yo‘llarini mustahkamlash. Telegram sinov muhiti. | Bo‘sh natija muvaffaqiyat hisoblanmaydi. Ruxsatsiz so‘rov yon ta’sir qilmaydi. Mahalliy rejimda tashqi model chaqirilmaydi. Alohida sinov hisobida chat va Telegram javobi tasdiqlanadi. |
| 2 · Intelligence | Xotira turi, manba, muddat, zid faktlar, tahrirlash va eksport. RAG uchun avval tanlangan papkadagi PDF, DOCX, matn, CSV va XLSX. Ajratish, metadata, to‘liq matn, vektor va qayta tartiblash. Task Planner, Research Agent va baholash. | Qidiruv boshqa loyiha hujjatini chiqarmaydi. Javob sahifa yoki bo‘lak manzilini ko‘rsatadi. O‘chirilgan manba indeks va keshda topilmaydi. Ishonchsiz fakt belgilangan. |
| 3 · Agent Platform | Supervisor, Agent Builder, talab bo‘yicha agent. Dastlab Research, Architect, Developer, QA, SysAdmin va Network. Keyin DevOps, Defensive Security, BI, Education, Personal Assistant, Document, Marketing va Data Analyst. Har biriga vosita, xotira, ruxsat, vaqt, model va token chegarasi. | Agentning boshqa loyiha xotirasi yoki berilmagan vositaga kirishi rad etiladi. Sinov topshiriqlari bo‘yicha sifat, vaqt va xarajat qayd etiladi. |
| 4 · Automation | Navbat, ustuvorlik, bog‘liqlik, checkpoint, pauza, bekor qilish, xavfsiz qayta urinish va dead-letter queue. Versiyali workflow va JSON import/eksport, scheduler, webhook, MCP, tasdiq va monitoring. | Uzilgan jarayon checkpointdan davom etadi. Bir xil identifikator bilan yon ta’sir takrorlanmaydi. Kerakli tasdiqdan oldin amal bajarilmaydi. Ogohlantirishlar birlashtiriladi. |
| 5 · Multimodal | Mahalliy wake word va STT/TTS, Uzbek/English/Russian. Push-to-talk, uzish, shovqin, seansni tiklash. Ruxsatli ekran va kamera, OCR, hujjat tahlili. Ro‘yxatdan o‘tgan Windows/Linux mijozlari uchun cheklangan masofaviy diagnostika. | Faollashuv signali mikrofon tayyor bo‘lganda beriladi. Yopilgan ruxsat bilan ekran va mikrofon ma’lumoti uzatilmaydi. Qurilma ulanishini bekor qilish amalda tekshiriladi. |
| 6 · Advanced Intelligence | Knowledge Graph, maqsadlar, prognoz va anomaliya tahlili, prompt versiyalari, AI natijalarini baholash va adaptiv model yo‘naltirish. | Nazorat to‘plamida sifat yoki xarajat yaxshilanishi o‘lchanadi. Taklif qilingan kod va siyosat o‘zgarishi test, review va tasdiqdan o‘tadi. |
| 7 · Production Hardening | CI, joylashtirish, yuk sinovi, kuzatuv, zaxira, avariyadan tiklash va kirish nazorati auditi. | Zaxiradan alohida muhitga tiklash o‘lchanadi. Testlar va pilot sinovlari o‘tadi. Xatoga javob va rollback hujjatlashtiriladi. |

## Foundation ish tartibi

1. F01 uchun natija qoidasi va regressiya sinovi.
2. F02 uchun log sanitizatsiyasi, request_id va xato kodlari.
3. F03–F04 uchun localhost va LAN rejimlarini tekshirish. Qurilma, token, ruxsat va bekor qilish matritsasi.
4. TaskEngine reja va tasdiq bosqichlarini mavjud desktop oqimi bilan bog‘lash. Bitta o‘qish amalini va bitta boshqariladigan yozish amalini pilot sifatida ishlatish.
5. Model Router. OpenAI, Anthropic Claude, Gemini, DeepSeek, Ollama, OpenAI-compatible va self-hosted adapterlar. Provayder sog‘ligi, streaming, rate limit, fallback, kontekst, kesh va kunlik, oylik hamda vazifa budjetini alohida tekshirish. Parallel baholash faqat sinov rejimida.
6. Token sarfi, uch tilda boshqaruv, lokal va bulut rejimlari sinovi. Qabul mezonlari uchun o‘lchovlar yozilgach limitlar belgilanadi.

## Control Center va integratsiyalar

40 sahifa yo‘l xaritasida bor. Har bir sahifa real ma’lumot yoki amal tayyor bo‘lganda chiqariladi.

| To‘plam | Sahifalar |
|---|---|
| Kundalik ish | Overview, AI Chat, Voice Assistant, Task Manager, Scheduler, Notifications, Settings |
| AI va bilim | AI Agents, Agent Builder, AI Models, Model Performance, Memory Center, Knowledge Base, Document Center, Research Center, Token Usage, Cost Management |
| Ish joyi | Project Management, Code Workspace, File Manager, Calendar, Email Center, Business Intelligence, Education Center, Reports, Analytics |
| Boshqaruv | Workflow Builder, Server Management, Device Management, Network Monitoring, Security Center, Integrations, API Management, MCP Management, Approval Center, System Health, Execution Logs, Audit Logs, Users & Roles, Backup & Recovery |

- Birinchi ulanishlar — Gemini va Ollama, so‘ng Git, Telegram, Gmail, Calendar va Drive. Keyingi guruhlar — GitLab, VS Code, Docker va CI/CD, Proxmox va VMware, Linux va Windows Server, Zabbix, Prometheus, Grafana, Wazuh, Cisco, MikroTik, Ruijie va WireGuard.
- Biznes va ta’lim integratsiyalari — SoftLink ERP, AXON Academy, CRM, buxgalteriya, to‘lov va SMS. OAuth va API hujjatlari, sinov muhiti va rollar tekshirilgandan keyin pilot qilinadi. Outlook, Microsoft 365, Notion, Home Assistant, MQTT, ESP32 va IoT ulanishlari ham shu tartibda.
- Har bir ulanishda credential reference, cheklangan scope, TLS, tezlik va timeout nazorati, sog‘liq signali va tahrirlanadigan konfiguratsiya. Monitoringda loglar va tizim ko‘rsatkichlari o‘qiladi. Xavfsizlik moduli mudofaa tahlili, konfiguratsiya tekshiruvi va hisobot bilan chegaralanadi.
- Interfeys uchun uch til, klaviatura, qidiruv, buyruqlar paneli, tushunarli kutish va xato holatlari, grafik va vidjetlar. Ruxsat berilmagan sahifalarda ma’lumot yuklanmaydi.

## Sinov tartibi

Unit va regressiya → integratsiya va API → ruxsat va prompt injection → UX, yuk va resurs → jonli provayder smoke → qabul. Hisobotda mock va jonli natija alohida qayd etiladi. 32 GB RAM profilida CPU, RSS, disk, tarmoq, p95, navbat yoshi va token sarfi o‘lchanadi. GPU mavjud bo‘lsa VRAM ham yoziladi. Har bosqichda o‘zgargan fayllar, DB migratsiyasi, siniqlar, xavfsizlik va keyingi ish [ish holati](IMPLEMENTATION_STATUS.md) da yangilanadi.
