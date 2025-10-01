
import os
import sys
import time
from dotenv import load_dotenv
from ai_module import GeminiAssistant
from web_module import WebSearcher
from sys_module import SystemController

load_dotenv()  # loads .env

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if not GEMINI_API_KEY:
    print('ERROR: GEMINI_API_KEY not set in .env. Copy .env.example -> .env and set it.')
    sys.exit(1)

assistant = GeminiAssistant(api_key=GEMINI_API_KEY)
searcher = WebSearcher(serpapi_key=os.getenv('SERPAPI_KEY'))
sysctl = SystemController()

PROMPT_HINT = "Type a command (search:, open:, run:) or a question. Type 'exit' to quit."
print('\n=== Astra (CLI) ===')
print(PROMPT_HINT)

while True:
    try:
        user = input('\nYou: ').strip()
    except (EOFError, KeyboardInterrupt):
        print('\nExiting...')
        break

    if not user:
        continue
    if user.lower() in ('exit', 'quit'):
        print('Goodbye from Astra!')
        break

    # Simple command parsing
    if user.lower().startswith('search:'):
        query = user.split(':', 1)[1].strip()
        print('Searching the web for:', query)
        results = searcher.search(query, top_k=3)
        # Let Gemini summarize/search results
        prompt = f"You are Astra, an AI assistant that got these web search snippets:\n\n{results}\n\nProvide a concise answer to: {query}"
        resp = assistant.ask(prompt)
        print('\nAstra:', resp)

    elif user.lower().startswith('open:'):
        target = user.split(':', 1)[1].strip()
        print('Opening:', target)
        ok, out = sysctl.open_target(target)
        if ok:
            print('OK:', out)
        else:
            print('ERROR:', out)

    elif user.lower().startswith('run:'):
        cmd = user.split(':', 1)[1].strip()
        print('Running command:', cmd)
        ok, out = sysctl.run_command(cmd)
        if ok:
            print('Command output:\n', out)
        else:
            print('ERROR:', out)

    else:
        # General question -> ask Gemini directly
        resp = assistant.ask(user)
        print('\nAstra:', resp)

