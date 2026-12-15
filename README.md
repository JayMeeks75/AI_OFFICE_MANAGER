# AI Office Manager

One home for everything an AI front desk does. The phone receptionist is the core. The other pieces plug in around it.

## What's here

| Folder | What it is | State |
|---|---|---|
| `phone_receptionist/` | Answers calls, texts and web chat (FastAPI, Twilio, ElevenLabs, OpenAI). Its own README lists the known bugs and fixes. | Scaffold, not running yet |
| `modules/social_media_content/` | Makes social posts, a content calendar, outreach messages and image prompts. Also has a lead and Google Maps scraper. | Has code, untested here |
| `modules/doc_preparation/` | Cleans, chunks and indexes documents into a searchable store (Ollama + Chroma). Could become the receptionist's knowledge base. | Has code, untested here |

## Planned (no code yet)

Appointment reminders, email reply assistant, website FAQ chatbot, Google review generator.

## How this was made

Copied from `PHONE_RECEPTIONIST\ai_receptionist` and `FRONT_DESK`. The originals were left untouched. Not copied: `.venv`, `__pycache__`, `.env` (keys stay in the old folder, copy it over yourself when you're ready) and the old `.git` history.

## Left behind in FRONT_DESK

- `AI Appointment Reminder System`: only two empty Python environments, no code.
- `AI Email Reply Assistant`, `Website FAQ Chatbot`, `google_review_generator`: empty folders.
- `folder-master`: a file organizer, not a front desk feature.
- `ultimate-search-toolkit`: search-query builder. Overlaps with research tools, not the front desk.

## Next steps

1. Make this a git repo.
2. Decide what replaces the old `phone-receptionist` entry in Project Dock.
3. Fix the receptionist bugs listed in `phone_receptionist\README.md`.
