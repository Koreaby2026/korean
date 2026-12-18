# Korean learning system

## What's inside

- **`index.html`** — 🌐 web app (open in browser, fully local). 3 tabs: Words / Sentences / Reading.
- **`serve.sh`** — local server for phone access
- **`vocab.csv`** — main DB. Columns: `korean,romanization,translation,status,category,unit,topic,example`. The `category` column decides which deck (and which download link) a word belongs to.

## 📦 Category decks (separate download links)

Each category builds into its own `.apkg` → its own link. Import just the one you want:

| Category | Words | Deck | Download link |
|---|---|---|---|
| `old` (старые карточки) | 414 | `Korean::Unit X` | https://koreaby2026.github.io/korean/korean.apkg |
| `teacher` (занятия с учителем, 1-1) | 34 | `Korean 1-1` | https://koreaby2026.github.io/korean/korean_teacher.apkg |
| `conversation` (учебник) | 21 | `Korean Conversation` | https://koreaby2026.github.io/korean/korean_conversation.apkg |
| `always-forget` (не запоминаются) | — | `Korean Always Forget` | https://koreaby2026.github.io/korean/korean_forget.apkg |
| `2A` (учебник, урок 2A) | — | `Korean 2A` | https://koreaby2026.github.io/korean/korean_2a.apkg |
| `exam` (слова к экзамену 2A, из Exam_prep_pack) | 128 | `Korean 2A Exam` | https://koreaby2026.github.io/korean/korean_2a_exam.apkg |
| уроки 1-1 по датам (конспекты из Уроки_1-1 + слова, которые забываю) | 123 | `Korean 1-1::Words I forget`, `Korean 1-1::<дата урока>` | https://koreaby2026.github.io/korean/korean_lessons.apkg |
| `2a-circled` (слова 2A, обведённые в 색인 учебника 11.12.2026) | 34 | `Korean 2A::Circled in index` | https://koreaby2026.github.io/korean/korean_2a_circled.apkg |
| `conversation-2a` (세종한국어 회화 2-1, слова уроков 1–7 из листов Печать_Conversation_2A) | 160 | `Korean Conversation 2A::Unit N` | https://koreaby2026.github.io/korean/korean_conversation_2a.apkg |

Regenerate after editing `vocab.csv`: `python build_anki.py`.

The lessons deck is separate from `vocab.csv`: word lists live inside `build_anki_lessons.py` (two cards per word, KO→EN and EN→KO, with example and note); run `python build_anki_lessons.py` → `korean_lessons.apkg` + `lessons_vocab.tsv`. Same for `build_anki_circled.py` → `korean_2a_circled.apkg` + `circled_vocab.tsv`, and `build_anki_conversation2a.py` (reads UNITS from Печать_Conversation_2A/build_vocab_sheets.py) → `korean_conversation_2a.apkg` + `conversation_2a_vocab.tsv`. Re-importing a newer file updates cards and keeps review progress.
- **`sentences.json`** — 30 sentences for full-translation practice
- **`texts.json`** — 6 short reading texts at TOPIK 1B level with glossaries
- **`quiz.py`** — terminal-based quiz (alternative to web; words only)
- **`stats.json`** — auto-created stats for the Python quiz
- **`anki_import.txt`** — Anki tab-separated import with tags

## 🌐 Web app (recommended)

**On the computer:** double-click `index.html` — it opens in your browser. Progress is saved to `localStorage`.

**On the phone** (same Wi-Fi):
```bash
cd ~/korean
./serve.sh
```
The script prints an address like `http://192.168.1.42:8765/` — open it in Safari and "Add to Home Screen" to get a native-feeling app icon.

Features:
- **Words tab:** modes 🔥 Forgotten / ✨ New / All / by topic / by unit. Direction 한→en or en→한. In en→한 mode the app accepts both hangul and romanization. Hint button shows romanization. "Show more often" flags a word as weak.
- **Sentences tab:** 30 full sentences. Type your translation, hit "reveal", then self-grade ✅/❌. Wrong sentences come up more often.
- **Reading tab:** 6 short texts at your level. Glossary terms in the text are underlined — click to reveal inline. Toggle full English translation and glossary panel.
- Session counter, "learned" badge (4+ answers, >85% accuracy)
- Export progress as JSON, reset stats

## Anki import

1. Open Anki desktop.
2. **File → Import** → pick `anki_import.txt`.
3. Card type `Basic`, separator `Tab`, field 1 = Front, field 2 = Back, field 3 = Tags. Enable "Allow HTML in fields".
4. Sync to phone.

Filtered decks via tags: `tag:forgotten`, `tag:unit3`, `tag:hobbies`, etc.

## Updating the dictionary

Edit `vocab.csv` directly (Numbers/Excel works). Same columns. After updates, ask me to regenerate `index.html` and `anki_import.txt`.

## Suggested rhythm

- **Daily:** 10–15 min Anki on the phone — SRS picks what to review.
- **2–3× a week:** open the web app, "Forgotten" mode, 10–20 cards.
- **Weekly:** ask me for a short text at your level using your forgotten words + 2–3 new ones. I have your full vocab.
- When a forgotten word is consistently right (3+ in a row) — change its `status` to `learned` in CSV.

## Things you can ask me

- "quiz me on forgotten" — I'll ask 10 words in chat
- "give me a text about [topic]" — short reading at your level with glossary
- "drill me on [grammar]" — 5 exercises
- "add to vocab: [words]" — I'll append to `vocab.csv`
- "show my weakest words" — top wrong-rate words from `stats.json`
