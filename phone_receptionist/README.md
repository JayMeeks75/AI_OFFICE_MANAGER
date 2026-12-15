# AI Receptionist Platform

An AI phone receptionist you can run for one business or for many (multi-tenant). A caller dials a number, the system answers,
works out why they called, replies in a natural voice, and keeps track of calls, businesses ("tenants"), plans and usage.
The code is a **FastAPI web service** with pieces for phone calls (Twilio), a language model (OpenAI), and speech (ElevenLabs).

> **Honest status: this is a scaffold, partly wired.** The server starts and some endpoints work, but several parts are not connected
> to each other yet and a few have bugs that stop them from running. Section 2 says exactly what works today, and Section 10 lists every
> known problem with its fix. Read those two sections before you spend time debugging.

| | |
|---|---|
| Project folder | `G:\WORKING-PROJECTS\PHONE_RECEPTIONIST\ai_receptionist` |
| Language / framework | Python, FastAPI, Uvicorn |
| Python | 3.14 (the existing `.venv` is 3.14.3; `pyproject.toml` says `>=3.14`) |
| Default address | `http://127.0.0.1:8000` (API docs at `/docs`) |
| Package tool | [uv](https://docs.astral.sh/uv/) (`uv.lock` included); `requirements.txt` also provided |
| Git | Yes (1 commit: "Initial commit - AI Receptionist platform") |

---

## 1. What it is meant to do

1. **Answer the phone.** Twilio sends each incoming call to this service's `/voice` address; the service answers with spoken instructions.
2. **Understand the caller.** Speech is turned into text, a simple intent check labels it (appointment, hours, location, price, general), and a small knowledge lookup finds a matching fact.
3. **Reply.** A language model writes a short, receptionist-style answer using the conversation so far; ElevenLabs turns it into a voice file.
4. **Serve many businesses.** Each tenant has a profile and plan; usage is counted per tenant.
5. **Tiers.** Bronze / Silver / Gold receptionist profiles switch features on and off (appointment capture, CRM push, SMS follow-up, custom voice, and so on).

---

## 2. What works today, and what doesn't

| Piece | State | Notes |
|---|---|---|
| Server starts (`python run.py`) | **Works** | Uvicorn with auto-reload |
| `GET /` status page | **Works** | Returns service name, environment, version |
| `GET /docs`, `/redoc` | **Works** | Interactive API docs |
| `GET /subscriptions/plans` | **Works** | Reads `config/plans/plans.json`. Run from the project folder |
| `POST /voice` (Twilio webhook) | **Works** | Plays a fixed greeting only; not connected to the AI yet |
| `GET /health` | **Fails (500)** | Reads `settings.APP_VERSION`, which doesn't exist (Fix 1) |
| `/calls/*`, `/tenants/*`, `/usage/*`, `/subscriptions/{id}` | **Fail (500)** | Need `settings.API_KEY`, which doesn't exist (Fix 1) |
| `POST /calls/handle` | **Fails** even after Fix 1 | Route and request model disagree (Fix 4) |
| AI answer pipeline (intent, knowledge, prompt, LLM) | **Written, not connected** | No route calls it. LLM code uses an old OpenAI call and `openai` isn't installed (Fix 3) |
| Voice output (ElevenLabs) | **Written, not connected** | `SpeechService.speak(text)` saves an MP3 to `audio/`; nothing calls it |
| Speech to text | **Mock only** | Returns placeholder text |
| Twilio adapter | **Broken import** | Imports a file that doesn't exist (Fix 5) |
| Database | **Not usable yet** | `scripts/bootstrap_db.py` fails on import (Fix 6). Calls, tenants and usage are kept in memory and lost on restart |
| Tests | **1 of 2 pass** | `test_health.py` imports a module that doesn't exist (Fix 7) |
| Docker | **Not working as written** | Wrong build context (Fix 8) |

---

## 3. Folder map

```
ai_receptionist/
  run.py                      starts the server (uses HOST/PORT from settings, auto-reload on)
  main.py                     leftover hello-world; ignore
  pyproject.toml, uv.lock     dependencies (uv)
  requirements.txt            dependencies (pip)
  .env                        YOUR keys and settings (never share or commit; already git-ignored)
  app/
    main.py                   the FastAPI app: routes, CORS, startup messages, /audio files
    prompt_builder.py         older prompt builder (history -> text); not used by the app
    api/routes/               HTTP endpoints
      health.py  calls.py  tenants.py  subscriptions.py  usage.py  twilio_voice_webhook.py
    core/
      config.py               settings read from .env
      security.py             API-key check, Twilio signature check, bearer-token helper
      middleware.py           request id + tracing (written, not switched on)
      logging.py              log format and level
      utils.py                ids, timestamps, phone cleanup, text helpers
    schemas/                  request/response shapes (call, tenant, subscription, usage)
    db/                       SQLAlchemy base, session, models (tenant, usage_event; call/subscription files are mislabeled)
    services/
      ai/                     ai_engine, intent_detector, knowledge_retriever, llm_service, prompt_builder
      conversation/           session_manager, conversation_agent, receptionist_orchestrator
      business/               call_service, tenant_service, subscription_service, usage_meter
      speech/                 elevenlabs_service, speech_service, transcription_service (mock), tts_service (placeholder)
      telephony/              base_adapter, mock_adapter, twilio_adapter
    workers/                  job_runner, tasks (stubs)
    prompts/receptionist_system.txt   the receptionist's instructions
  config/
    settings.yaml             platform, storage and billing numbers (not read by the code yet)
    plans/plans.json          subscription plans served by /subscriptions/plans
    receptionist_profiles/    bronze.json, silver.json, gold.json (feature flags and limits)
  scripts/                    bootstrap_db.py, init_db.sh, run_dev.py, smoke_test.py
  docker/                     Dockerfile, docker-compose.yml
  tests/                      test_health.py, test_smoke.py, test_voice_flow.py (empty)
  audio/                      generated voice files are saved here and served at /audio
  storage/                    recordings, transcripts, logs, exports (empty folders)
  ai_backend/                 only a file_tree.txt (an old outline)
```

---

## 4. Install

You need Python 3.14 and [uv](https://docs.astral.sh/uv/) (`pip install uv` if you don't have it).

**Use the existing environment (normal case)** from Project Dock: **Phone Receptionist > Terminal** opens PowerShell in this folder with the `.venv` active.

**Rebuild from scratch:**

```powershell
cd G:\WORKING-PROJECTS\PHONE_RECEPTIONIST\ai_receptionist
uv sync                                  # builds .venv from pyproject.toml + uv.lock
```

or with plain pip:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

PowerShell won't run `Activate.ps1`? Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or skip activation and use
`.\.venv\Scripts\python.exe` directly.

**Add the missing AI package** (needed once the AI pipeline is connected; see Fix 3):

```powershell
uv add "openai<1"        # the code uses the old openai.ChatCompletion call
```

---

## 5. Configure (`.env`)

Settings are read from a file named `.env` in the project folder. One `NAME=value` per line, no quotes needed.
There is no `.env.example`, so create or edit `.env` by hand.

| Setting | Default | What it is |
|---|---|---|
| `APP_ENV` | `development` | Label shown on `/` and in startup output |
| `HOST` | `127.0.0.1` | Address to listen on. `127.0.0.1` = this PC only. `0.0.0.0` = any device on your network |
| `PORT` | `8000` | Port. Uncle Jay Knows also uses 8000, so change one if you run both |
| `LOG_LEVEL` | `info` | `debug`, `info`, `warning`, `error` |
| `SECRET_KEY` | `change-this-in-production` | App secret. Change it before real use |
| `DATABASE_URL` | `sqlite:///storage/database.db` | Database location |
| `AUDIO_STORAGE_PATH` | `audio` | Where voice files are stored |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER` | empty | Your Twilio account details and number |
| `ELEVENLABS_API_KEY` | empty | Needed for voice output. The service refuses to start without it |
| `ELEVENLABS_VOICE_ID` | empty | Voice to use (the code currently uses a built-in default voice either way) |
| `OPENAI_API_KEY` | empty | Needed for AI replies |

Settings the code reads but does **not** define yet (add them with Fix 1): `API_KEY`, `APP_VERSION`, `JWT_SECRET`, `OPENAI_MODEL`.

Other config files:

| File | Purpose |
|---|---|
| `config/plans/plans.json` | The plan catalog the API returns: starter ($49), growth ($199), enterprise ($999) |
| `config/receptionist_profiles/*.json` | Tier feature flags and limits (see section 7). Currently invalid JSON (Fix 9) |
| `config/settings.yaml` | Platform and billing numbers. Not read by any code yet |
| `app/prompts/receptionist_system.txt` | The receptionist's personality and rules. Edit this to change how it behaves |

**Keep keys private.** `.env` is git-ignored. Never paste keys into chat or commit them. If a key was ever shared, rotate it in that provider's dashboard.

---

## 6. Run it

```powershell
cd G:\WORKING-PROJECTS\PHONE_RECEPTIONIST\ai_receptionist
python run.py
```

Then open:

| Address | What you see |
|---|---|
| `http://127.0.0.1:8000/` | Service status |
| `http://127.0.0.1:8000/docs` | Interactive API page, try every endpoint here |
| `http://127.0.0.1:8000/subscriptions/plans` | The plan catalog |

Stop with `Ctrl+C`. Always start it **from the project folder**, because plan files and the `audio/` folder are found by relative path.

Alternative: `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000` (run from the project folder).

### Quick check from PowerShell
```powershell
Invoke-RestMethod http://127.0.0.1:8000/
Invoke-RestMethod http://127.0.0.1:8000/subscriptions/plans
```

---

## 7. API reference

Protected endpoints are meant to require the header `X-API-Key: <your key>`. If `API_KEY` is left unset, protection is meant to be off.
(Today every protected endpoint returns 500; see Fix 1.)

| Method | Path | Protected | What it does |
|---|---|---|---|
| GET | `/` | no | Service status |
| GET | `/health` | no | Liveness check |
| GET | `/health/ready` | no | Readiness check (basic) |
| GET | `/subscriptions/plans` | no | List plans |
| GET | `/subscriptions/{tenant_id}` | yes | A tenant's subscription (placeholder: always `starter`) |
| GET | `/tenants/` | yes | List tenants |
| GET | `/tenants/{tenant_id}` | yes | One tenant, or 404 |
| POST | `/tenants/` | yes | Create a tenant. Body: `{"id": "acme", "name": "Acme Plumbing", "phone": "+15551234567"}`. 400 if the id exists |
| POST | `/calls/inbound` | yes | Register an incoming call. Body: `call_sid`, `from_number`, `to_number`, optional `tenant_name` |
| POST | `/calls/handle` | yes | Record a call event. Intended body: `call_sid`, `caller_text`, `tenant_name` |
| GET | `/usage/summary/{tenant_id}` | yes | Event count for a tenant |
| GET | `/usage/events/{tenant_id}` | yes | Usage events for a tenant |
| GET/POST | `/voice` | no | Twilio voice webhook. Returns TwiML (XML) with a spoken greeting |
| GET | `/audio/<file>` | no | Serves generated voice files |

Example (once Fix 1 is in):

```powershell
$h = @{ "X-API-Key" = "your-key" }
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/tenants/ -Headers $h -ContentType "application/json" `
  -Body '{"id":"acme","name":"Acme Plumbing","phone":"+15551234567"}'
```

### Receptionist tiers (`config/receptionist_profiles`)

| Feature | Bronze | Silver | Gold |
|---|---|---|---|
| After-hours mode | yes | yes | yes |
| Call recording, basic summary | yes | yes | yes |
| Appointment capture | no | yes | yes |
| CRM push | no | yes | yes |
| Custom voice | no | yes | yes |
| SMS follow-up | no | yes | yes |
| Priority routing, advanced reporting, multi-location | no | no | yes |
| Included minutes | 300 | 1,200 | 5,000 |
| Concurrent calls | 1 | 3 | 10 |

(All three files currently show the same price, 999; Fix 9.)

### How a reply is built (the AI path)

`ReceptionistOrchestrator` > `ConversationAgent` > `AIEngine`: detect intent (keywords: appointment, hours, location, price) >
look up a matching fact in `KnowledgeRetriever` (placeholder facts: hours 9 to 6 Mon-Fri, "123 Main Street", "from $50") >
build a prompt with the conversation history > ask the language model > save the turn in `SessionManager` (in memory).
Replace the placeholder facts with each business's real details before using it.

---

## 8. Connect a real phone number (Twilio)

1. Create a Twilio account and buy a number. Put the SID, token and number in `.env`.
2. Twilio can't reach `127.0.0.1`. Expose your PC with a tunnel such as ngrok or Cloudflare Tunnel, pointing at port 8000. You get a public `https://...` address.
3. In the Twilio console, open your number and set **A call comes in** to **Webhook**, `POST`, `https://<your-public-address>/voice`.
4. Call the number. You should hear: "Hello. Thank you for calling. Your AI receptionist is now active."

That greeting is all the webhook does today. Connecting speech recognition, the AI pipeline and spoken replies to this route is the main remaining build step.
Also read the security note in section 10 (Twilio signatures are not checked yet).

---

## 9. Tests, smoke test, Docker

**Tests** (from the project folder):
```powershell
python -m pytest -q
```
`test_smoke.py` passes. `test_health.py` fails until Fix 7. `test_voice_flow.py` is empty.

**Smoke test** (server must be running in another window):
```powershell
python scripts\smoke_test.py
```
Calls `/health`, `/calls/inbound` and `/calls/handle`. It stops at an `ipdb` breakpoint first; remove those two lines (Fix 10).

**Docker** (`docker/docker-compose.yml`): defines the API plus Redis and Postgres containers. As written it will not build; see Fix 8. The app does not use Redis or Postgres yet.

---

## 10. Troubleshooting and known problems

### Symptom lookup

| What you see | Cause | Fix |
|---|---|---|
| `GET /health` returns 500, log says `'Settings' object has no attribute 'APP_VERSION'` | Missing setting | Fix 1 |
| Any `/calls`, `/tenants`, `/usage` call returns 500, log says no attribute `API_KEY` | Missing setting | Fix 1 |
| `ModuleNotFoundError: No module named 'app'` when running a script | Script run from the wrong place | Run from the project folder as a module: `python -m scripts.bootstrap_db`. Or set `$env:PYTHONPATH = (Get-Location).Path` first |
| `ImportError: cannot import name 'Call' from 'app.db.models.call'` | The model files contain the wrong content | Fix 6 |
| `ModuleNotFoundError: No module named 'openai'` | Package not installed | Fix 3 |
| `AttributeError: module 'openai' has no attribute 'ChatCompletion'` | Newer OpenAI package; the code uses the old call | Fix 3 |
| `ModuleNotFoundError: No module named 'app.services.telephony.base'` | Wrong import in `twilio_adapter.py` | Fix 5 |
| `AttributeError: 'CallHandleRequest' object has no attribute 'tenant_id'` | Request model doesn't match the route | Fix 4 |
| `ValueError: ELEVENLABS_API_KEY is missing` | Key not in `.env` | Add the key and restart |
| `FileNotFoundError: Plan file not found: config\plans\plans.json` | Server started from another folder | `cd` to the project folder, then start it |
| `Address already in use` / port 8000 busy | Another program (Uncle Jay Knows uses 8000) | Set `PORT=8010` in `.env` and restart, or stop the other program |
| JSON error reading a profile file: `Expecting ',' delimiter` | Missing comma | Fix 9 |
| `uv sync` says Python 3.14 not found | Python 3.14 not installed | `uv python install 3.14`, or lower `requires-python` in `pyproject.toml` if you want an older Python |
| Twilio says "application error" on a call | Public address wrong, tunnel closed, or server stopped | Check the tunnel is running, the URL ends in `/voice`, method is POST, and the server shows the request |
| Twilio can't reach it | `HOST=127.0.0.1` is fine with a tunnel; but direct access from other PCs needs `0.0.0.0` | Use a tunnel, or set `HOST=0.0.0.0` and open the firewall (private networks only) |
| Changes to `.env` ignored | Settings are read at startup | Stop and restart the server |
| Server restarts constantly | `reload=True` watching a changing folder | Fine in development. Use `uvicorn app.main:app` without `--reload` for steady running |

### The fix list (in the order to do them)

**Fix 1: add missing settings.** In `app/core/config.py`, inside `class Settings`, add:
```python
    APP_VERSION: str = "1.0.0"
    API_KEY: str | None = None          # None = API key check is off
    JWT_SECRET: str | None = None
    OPENAI_MODEL: str = "<a chat model your OpenAI account can use>"
```
Then `/health` and every protected endpoint stop returning 500. To turn protection on, set `API_KEY=...` in `.env` and send it as `X-API-Key`.

**Fix 2: Python version note.** `pyproject.toml` needs 3.14; the old README said 3.12. Pick one and make `.python-version`/`requires-python` agree with your venv.

**Fix 3: AI package.** `openai` is not in `requirements.txt` or `pyproject.toml`. Either `uv add "openai<1"` (matches the code), or rewrite `app/services/ai/llm_service.py` for the current OpenAI client and then `uv add openai`.

**Fix 4: call handling.** `POST /calls/handle` reads `payload.tenant_id`, `from_number`, `to_number`, but the request model (`app/schemas/call.py`) has `call_sid`, `caller_text`, `tenant_name`. Make them agree, and route `caller_text` into `ReceptionistOrchestrator.handle_customer_input(...)` so the AI actually answers.

**Fix 5: Twilio adapter.** `app/services/telephony/twilio_adapter.py` imports `app.services.telephony.base.TelephonyAdapter`, but the file is `base_adapter.py` and the class is `VoiceAdapter` with different methods. Align the names and methods.

**Fix 6: database models.** `app/db/models/call.py` and `subscription.py` contain Pydantic schemas (copied from `schemas/`), not database tables. Write real SQLAlchemy `Call` and `Subscription` models like `tenant.py` does. `app/db/base.py` also defines `Base` twice; keep one. Then `python -m scripts.bootstrap_db` can create the tables, and the in-memory services can move to the database.

**Fix 7: test import.** `tests/test_health.py` imports `app.api.main`; the real app is `app.main`. Change the import, then add tests for the working routes.

**Fix 8: Docker.** `docker-compose.yml` uses `build: .` from inside `docker/`, so it can't see the project. Use `build: { context: .., dockerfile: docker/Dockerfile }`, point `env_file` at `../.env`, and use a Python 3.14 image to match.

**Fix 9: profile files.** `bronze.json`, `silver.json` and `gold.json` are missing a comma after `"overage_per_minute"`, so they are not valid JSON, and all show `price_monthly: 999`. `config/settings.yaml` lists 199 / 499 / 999 for the same tiers, and `plans.json` uses different plan names; decide one set of names and prices.

**Fix 10: scripts.** `scripts/smoke_test.py` imports `ipdb` and calls `ipdb.set_trace()`; delete both lines. `scripts/run_dev.py` is actually a bash script saved as `.py`; use `python run.py` instead.

### Security notes (read before going live)
- **CORS is open to everyone** (`allow_origins=["*"]`). Restrict it to your own domain.
- **API key is off by default.** Set `API_KEY` before exposing the service.
- **Twilio requests are not verified.** `verify_twilio_request` exists but isn't attached to `/voice`, and its signature check is a simplified version that real Twilio signatures won't match. Use `twilio.request_validator.RequestValidator` for the real check.
- **`SECRET_KEY` is the placeholder** until you change it.
- **Call recording and transcripts are personal data.** Know your local rules on recording calls and telling callers they are speaking to an AI.
- Anything in `.env` is a secret; rotate any key that has ever been pasted somewhere public.

---

## 11. What to build next

1. Apply Fixes 1 to 10 so everything that exists actually runs.
2. Connect `/voice` to speech recognition + `ReceptionistOrchestrator` + ElevenLabs, so a call becomes a real conversation.
3. Replace the placeholder business facts with per-tenant knowledge.
4. Move tenants, calls, and usage into the database.
5. Use the tier profiles to switch features per tenant.
6. Add Twilio signature checks, an API key, and restrict CORS.
