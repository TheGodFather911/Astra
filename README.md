
# Astra — AI Desktop Assistant (Gemini-powered)

## Quick start
1. Copy `.env.example` to `.env` and fill `GEMINI_API_KEY` (and `SERPAPI_KEY` if you have one).
2. Create a virtualenv and install requirements:

```bash
python -m venv venv
source venv/bin/activate    # or venv\\Scripts\\activate on Windows
pip install -r requirements.txt
```

3. Run Astra (CLI):

```bash
python main.py
```

## Usage examples
- `search: latest rocket launches` — searches web and returns a concise answer.
- `open: notepad` — opens allowed app (depending on OS and whitelist).
- `run: ls -la` — runs a whitelisted shell command and returns output.
- Any plain text will be forwarded to Gemini for general Q&A.

## Security notes
- System commands are strictly whitelisted in `sys_module.WHITELISTED_COMMANDS`.
- Don't run this as admin/root; follow best security practices.

---