# JARVIS GEMINI API · Arxitektura qarorlari

## Bugungi oqim

```mermaid
flowchart LR
    Qt[PyQt6 oynasi] --> Live[JarvisLive]
    Mic[Ovoz] --> Live
    Phone[FastAPI va WebSocket] --> Live
    Live --> Models[Gemini Live yoki mahalliy pipeline]
    Live --> Registry[ActionRegistry va PluginRegistry]
    Registry --> Workers[Ishchi oqimlar]
    Workers --> Tasks[TaskEngine va RoutineEngine]
    Tasks --> Files[JSON va hisobotlar]
    Cloud[Cloud Runtime] --> Box[ToolBox]
    Box --> Workers
```

Diagramma asosiy bog‘lanishlarni ko‘rsatadi. Telefon va server yo‘llari ixtiyoriy. Ishchi oqimlar interfeysga faqat `player` metodlari va Qt signallari orqali murojaat qiladi.

## Taklif etilayotgan chegaralar

1. **Kirish.** Chat, ovoz, jadval, telefon va Telegram so‘rovlari uchun request_id, user_id, device_id, origin, project_id, deadline va maxfiylik sinfini tuzish. Ishonchli identifikatorlar autentifikatsiyadan olinadi.
2. **Rejalash.** Mavjud TaskEngine va agent profillarini kengaytirish. Supervisor maqsad, yetishmagan ma’lumot, bog‘liqlik, to‘qnashuv va har qadamning tekshiruvini belgilaydi. Ishonch yetmasa savol beradi.
3. **Ruxsat.** Reja tuzishda va amal bajarilishidan oldin bir xil siyosatni tekshirish. Har bir qadam uchun resurs, amal, tasdiq, xarajat va vaqt chegarasi qayta tekshiriladi.
4. **Model.** Mavjud `core.gemini` kirish nuqtasini saqlash. Oldin maxfiylik, imkoniyat va budjet bo‘yicha filtrlash. Keyin sifat, tezlik, narx, kontekst va uskuna bo‘yicha tanlash. Mahalliy rejimda tashqi xizmatga o‘tish yopiq.
5. **Bajarish.** Vosita bir marta chaqiriladi. Yon ta’sirli amalda noaniq javobdan keyin holatni o‘qib tekshirish talab qilinadi. Xavfsiz qayta urinishlar soni cheklangan, oraliq vaqt bosqichma-bosqich uzayadi.
6. **Tekshirish va hisobot.** `done` uchun dalil, `started` uchun ish identifikatori, `unverified` uchun sabab, `failed` uchun xato, `ask` uchun aniq savol. Javobdan keyin xotiraga faqat ruxsatli faktlar yoziladi. Hozirgi matnli vositalar uchun moslik qatlami saqlanadi.
7. **Kuzatuv.** Bitta request_id reja, tasdiq, vosita, xarajat va natijani bog‘laydi. Logda xom prompt, fayl yoki maxfiy qiymat bo‘lmaydi.

## Texnologiya tanlovi

| Qaror | Asos va qayta ko‘rish sharti |
|---|---|
| Python modulli monolit, PyQt6 va FastAPI saqlanadi | Windows ovozi va vositalar allaqachon ishlaydi. Alohida servis faqat o‘lchangan yuk yoki izolyatsiya talabi bilan ajratiladi. |
| Ubuntu server va Windows mijoz bosqichma-bosqich | Mikrofon, kamera, GUI va qurilma kaliti mijozda qoladi. Server ish navbati va siyosatni yuritadi. Tashqi kirish dastlab yopiq. |
| PostgreSQL va pgvector keyingi tajriba | Avval faylli saqlash interfeysi ajratiladi. Bir nechta foydalanuvchi, tranzaksiya va qidiruv sinovidan so‘ng ko‘chiriladi. |
| Redis, Laravel, Vue, LangGraph va Kubernetes alohida qaror | Ikkinchi backend yoki klaster uchun hozircha isbotlangan ehtiyoj yo‘q. Veb-panel murakkablashsa Vue va TypeScript prototipi solishtiriladi. |
| 32 GB RAM, GPU ixtiyoriy | Avval bitta lokal model, talab bo‘yicha agent, cheklangan parallelizm va foydalanilmagan modelni bo‘shatish. Resurs yetmaganda navbatga qo‘yish. |

## Taklif etilayotgan ma’lumotlar modeli

Quyidagi ERD migratsiya uchun loyiha. Ishchi bazaga o‘zgarish kiritilmagan.

```mermaid
erDiagram
    users ||--o{ user_roles : has
    roles ||--o{ user_roles : assigned
    roles ||--o{ role_permissions : grants
    permissions ||--o{ role_permissions : defines
    users ||--o{ devices : registers
    users ||--o{ projects : owns
    projects ||--o{ goals : tracks
    goals ||--o{ tasks : groups
    tasks ||--o{ task_executions : attempts
    agents ||--o{ task_executions : handles
    task_executions ||--o{ approvals : requires
    task_executions ||--o{ token_usage : consumes
    token_usage ||--o{ cost_records : prices
    ai_providers ||--o{ ai_models : offers
    ai_models ||--o{ token_usage : accounts
    agents ||--o{ agent_tools : allows
    tools ||--o{ agent_tools : assigned
    projects ||--o{ conversations : contains
    conversations ||--o{ messages : contains
    projects ||--o{ memories : scopes
    projects ||--o{ knowledge_sources : permits
    knowledge_sources ||--o{ documents : supplies
    documents ||--o{ chunks : splits
    chunks ||--o{ embeddings : indexes
    workflows ||--o{ workflow_executions : runs
    workflows ||--o{ schedules : triggers
    integrations ||--o{ credential_refs : uses
    users ||--o{ notifications : receives
    users ||--o{ settings : configures
    task_executions ||--o{ evaluation_results : measures
    devices ||--o{ system_metrics : reports
    users ||--o{ audit_logs : acts
    audit_logs ||--o{ security_events : flags
```

- Asosiy kalit UUID, vaqt UTC. Aloqa jadvallarida juft kalit yagona. Har shaxsiy yozuv egasi yoki loyihasi orqali ajratiladi. Bir loyiha ichidagi havolalar uchun tarkibli FK va cheklangan o‘chirish. Audit zanjirini kaskadli o‘chirishga yo‘l qo‘yilmaydi.
- Indekslar — tasks(owner_id, status, priority, run_at), messages(conversation_id, created_at), audit_logs(request_id, created_at), memories(owner_id, project_id, expires_at). Amal uchun unique(owner_id, idempotency_key), hujjatda unique(source_id, content_hash, version). Matnga GIN, vektor indeksiga ehtiyoj o‘lchovdan keyin baholanadi.
- **Ko‘chirish.** Shifrlangan nusxa olish → vaqtinchalik bazaga import → yozuv soni, mazmun xeshi va FK solishtirish → faqat o‘qish sinovi → qisqa yozish tanaffusi va farqlarni ko‘chirish → almashtirish. Xatoda eski saqlashga qaytish, yangi yozuvlarni solishtirmasdan tashlab yubormaslik.
- **Saqlash taklifi.** Xom audio va ekran tasviri odatda saqlanmaydi. Metrikalar 30 kun, audit 180 kun, kundalik shifrlangan nusxalar 30 kun. Bu muddatlar joriy etishdan avval kelishiladi. Xotira o‘chirilsa indeks, hosila va kesh ham tozalanadi. Nusxadan tiklanganda o‘chirishlar qayta qo‘llanadi.
