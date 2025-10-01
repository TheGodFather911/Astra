import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from ai_module import GeminiAssistant
from web_module import WebSearcher
from sys_module import SystemController
import os
from dotenv import load_dotenv

load_dotenv()
assistant = GeminiAssistant(api_key=os.getenv('GEMINI_API_KEY'))
searcher = WebSearcher(serpapi_key=os.getenv('SERPAPI_KEY'))
sysctl = SystemController()

class AstraApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Astra — AI Desktop Assistant')
        self.geometry('700x500')

        self.entry = tk.Entry(self, font=('Arial', 14))
        self.entry.pack(fill='x', padx=8, pady=8)
        self.entry.bind('<Return>', self.on_submit)

        self.output = ScrolledText(self, state='normal')
        self.output.pack(fill='both', expand=True, padx=8, pady=8)

    def on_submit(self, event=None):
        text = self.entry.get().strip()
        if not text:
            return
        self.output.insert('end', '\nYou: ' + text + '\n')
        self.entry.delete(0, 'end')
        if text.lower().startswith('search:'):
            q = text.split(':', 1)[1].strip()
            res = searcher.search(q)
            prompt = f"These search snippets:\n{res}\nAnswer concisely: {q}"
            ans = assistant.ask(prompt)
            self.output.insert('end', '\nAstra: ' + ans + '\n')
        else:
            ans = assistant.ask(text)
            self.output.insert('end', '\nAstra: ' + ans + '\n')

if __name__ == '__main__':
    AstraApp().mainloop()
