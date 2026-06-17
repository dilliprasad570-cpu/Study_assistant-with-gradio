# AI Study Assistant

A simple AI-powered study assistant that answers your questions in different personality styles — **Friendly** or **Academic**.

Built with Python, Gradio, and NVIDIA's GPT API.

---

## How It Works

1. You type a study question
2. You pick a personality style (Friendly or Academic)
3. The app sends your question + personality prompt to NVIDIA's AI model
4. The AI responds, and the answer appears on the page

---

## Architecture

```
┌─────────────────────────────────────────────────┐
│                  User (Browser)                 │
│         http://127.0.0.1:7860                   │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│              Gradio Web Interface               │
│   Handles the UI — text box, radio buttons,     │
│   submit button, and output display             │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│           study_assistant() function            │
│   Combines the question + personality prompt    │
│   and sends it to the API                       │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│        NVIDIA NIM API (Cloud)                   │
│   Model: openai/gpt-oss-120b                    │
│   Processes the request and returns a response  │
└─────────────────────────────────────────────────┘
```

---

## Project Structure

```
├── app.py        → Main application (API setup, function, UI — all in one file)
├── .env          → Stores the NVIDIA API key (never push this to GitHub)
├── .gitignore    → Prevents .env and .venv from being uploaded
└── .venv/        → Python virtual environment with installed packages
```

---

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/dilliprasad570-cpu/Study_assistant-with-gradio.git
cd Study_assistant-with-gradio
```

**2. Create virtual environment and install packages**
```bash
python -m venv .venv
.venv\Scripts\Activate          # Windows
pip install openai gradio python-dotenv
```

**3. Add your API key**

Create a `.env` file:
```
NVIDIA_GPT_API_KEY=your_key_here
```
Get a free key at [build.nvidia.com](https://build.nvidia.com/explore/discover)

**4. Run**
```bash
python app.py
```
Open `http://127.0.0.1:7860` in your browser.

---

## Notes

- The code is well-commented — read `app.py` for detailed explanations of each section
- Don't push `.env` to GitHub (`.gitignore` handles this)
- Use `demo.launch(share=True)` instead of `debug=True` to get a public shareable link
