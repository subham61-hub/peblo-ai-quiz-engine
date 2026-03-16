# Submission Notes

## Current Status

- Backend setup is complete.
- SQLite database wiring is complete.
- Seed data script is included.
- API docs are available through Swagger.
- Quiz generation supports OpenAI with automatic mock fallback.
- Health/status endpoints expose fallback state clearly.
- Windows launcher script is included at `scripts/run_backend.ps1`.

## Recommended Demo Steps

1. Run `python scripts/seed_data.py`
2. Run `powershell -ExecutionPolicy Bypass -File scripts/run_backend.ps1`
3. Open `http://127.0.0.1:8000/docs`
4. Show `GET /quiz`
5. Show `POST /submit-answer`
6. Show `POST /ingest` and `POST /generate-quiz`
7. Show `GET /health/details` or `GET /llm-status`

## Notes

- If a live OpenAI request fails, the app falls back to deterministic mock generation.
- `POST /generate-quiz` returns `generation_provider` and `fallback_reason`.
- For local review, the project is fully demoable even without live OpenAI quota.
