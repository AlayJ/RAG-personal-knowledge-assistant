# 🧠 RAG-Based Personal Knowledge Assistant

A Retrieval-Augmented Generation (RAG) powered personal AI assistant that answers questions about a professional background by grounding responses in a PDF (LinkedIn export/resume) and a text summary.

## Features
- Grounded answers using local PDF + summary text context
- Gradio chat UI
- OpenAI tool-calling:
  - Captures emails for follow-up
  - Logs unknown questions
- Optional Pushover notifications (no-op if not configured)

## Setup
1. Put your files here:
- `me/linkedin.pdf`
- `me/summary.txt`

2. Create `.env` (copy from `.env.example`) and set:
- `OPENAI_API_KEY=...`

(Optional) Configure Pushover:
- `PUSHOVER_TOKEN=...`
- `PUSHOVER_USER=...`

## Install & Run
```bash
pip install -r requirements.txt
python app.py
```

