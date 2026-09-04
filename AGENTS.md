# AGENTS.md

## Cursor Cloud specific instructions

This repo is the assignment set for CS146S (a Stanford course). It is a single
Poetry-managed Python project (Python 3.12) split into `week*/` directories.
The recurring runnable product is a **FastAPI + SQLite "Action Item Extractor"**
web app that lives in `week2/` and (progressively refactored) in
`week4/`, `week5/`, `week6/`, `week7/`. `week1`/`week3`/`week8` are scripts or
docs only. `week7` is the most advanced app and a good default.

### Environment / dependencies

- Dependencies are managed by **Poetry** (installed at `~/.local/bin/poetry`)
  and installed into a Poetry-managed virtualenv. The startup update script runs
  `poetry install`, so deps are ready when an agent session begins. No conda is
  used despite the root `README.md` mentioning it.
- There is **no external datastore or container stack**. Persistence is an
  embedded SQLite file at `<week>/data/app.db`, auto-created and seeded from
  `<week>/data/seed.sql` on app startup. Nothing else needs to be running.

### Running / testing an app (per-week `Makefile` targets)

- The `Makefile` targets (`run`, `test`, `lint`, `format`, `seed`) call bare
  executables (`uvicorn`, `pytest`, `ruff`, `black`). These live only in the
  Poetry virtualenv, so **prefix make with `poetry run`** (e.g.
  `poetry run make run`) or use `poetry run uvicorn ...` directly. Running bare
  `make run` fails with `uvicorn: not found`.
- Run (dev, hot-reload): `cd week7 && poetry run make run` → serves the frontend
  at `http://localhost:8000/` and Swagger docs at `http://localhost:8000/docs`.
  Override host/port with `HOST`/`PORT` env vars.
- Test: `cd week7 && poetry run make test` (pytest).
- Lint / format: `cd week7 && poetry run make lint` / `poetry run make format`.
  Note: `ruff check` currently reports a pre-existing import-sort finding in
  `week7/backend/tests/conftest.py`; it is not caused by environment setup.

### LLM features (optional)

- `week1/*.py` scripts and `week2`'s LLM extraction path call a local **Ollama**
  server (model `llama3.1:8b`) via the `ollama` Python client. Ollama is **not**
  installed and is **not** required for weeks 4–7 apps or their tests. The
  `week2` app imports `ollama` at module load (the Python package is installed),
  but the Ollama daemon is only needed when the LLM extraction path is invoked.
