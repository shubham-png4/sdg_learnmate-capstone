# LearnMate — Personalized AI Learning Assistant

A student-focused SDG 4 capstone prototype. LearnMate provides a subject-aware tutoring interface, beginner/intermediate/advanced levels, a short quiz, and learning activity statistics.

## Features
- Responsive learning dashboard
- Subject selection: Mathematics, Computer Science, Science
- Level-aware explanations with worked examples
- Quick three-question knowledge check
- SQLite storage for questions and quiz attempts
- Progress metrics and health endpoint

## Tech stack
- **Python 3.10+** — application logic
- **Flask** — web framework and REST endpoints
- **HTML5 + CSS3 + JavaScript** — responsive frontend and interaction
- **SQLite** — local persistence
- **Fetch API / JSON** — frontend-backend communication
- **Git + GitHub** — version control and open-source hosting

> Transparency: this is a working AI-tutor-style prototype using a small built-in topic knowledge base and structured teaching prompts. It does not call a live LLM. A real generative AI model can be connected later through a server-side API key; never expose API keys in browser JavaScript or commit them to GitHub.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open **http://127.0.0.1:5000** in your browser.
     Or 
1)python -m pip install -r .\learnmate_capstone\requirements.txt 
(Wait until installation finishes. You should see something like:

Successfully installed Flask ...) 
2.python .\learnmate_capstone\app.py
3.http://127.0.0.1:5000


Demo :https://drive.google.com/file/d/1bELGEqFbxdN3p7oXlrETxV0b0scNtEjt/view?usp=drivesdk
## Test the app
- Ask Mathematics: `Explain Laplace transform`
- Ask Computer Science: `What is DBMS?`
- Ask Science: `Explain Newton's second law`
- Open Quick Quiz, select answers, and submit.
- Check `http://127.0.0.1:5000/health` for application status.

## API endpoints
- `GET /` — dashboard
- `POST /api/ask` — `{ "question": "...", "subject": "Mathematics", "level": "Beginner" }`
- `GET /api/stats` — question and quiz metrics
- `POST /api/quiz` — `{ "topic": "...", "answers": ["b", "a", "c"] }`
- `GET /health` — status check

## Suggested GitHub publication
Create a public repository named `learnmate-sdg4-capstone`, upload the contents of this folder, and paste the repository URL into your final assignment document. The repository link is intentionally left blank until you publish it under your own GitHub account.

## Future scope
Connect a hosted LLM (OpenAI or Hugging Face inference), add multilingual support, upload-and-summarize notes, teacher/admin analytics, accessibility features, adaptive quizzes, and secure student accounts.

## License
MIT — see `LICENSE`.
