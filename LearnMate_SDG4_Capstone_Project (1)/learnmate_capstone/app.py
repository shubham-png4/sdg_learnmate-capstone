from flask import Flask, render_template, request, jsonify
import sqlite3, os, re
from datetime import datetime

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), "learnmate.db")

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT, subject TEXT, question TEXT,
            answer TEXT, created_at TEXT)""")
        con.execute("""CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT, topic TEXT, score INTEGER,
            total INTEGER, created_at TEXT)""")

def tutor_reply(question, subject, level):
    q = question.lower().strip()
    bank = {
      "mathematics": [
        (["derivative", "differentiate"], "A derivative tells you how fast a quantity changes.\\n\\nExample: if y = x², then dy/dx = 2x.\\n\\nSteps: bring the power down, then reduce the power by one. So d(xⁿ)/dx = n·xⁿ⁻¹."),
        (["integral", "integration"], "Integration is the reverse process of differentiation.\\n\\nExample: ∫x² dx = x³/3 + C.\\n\\nRule: ∫xⁿ dx = xⁿ⁺¹/(n+1) + C, for n ≠ −1."),
        (["laplace"], "The Laplace transform converts a time-domain function into an s-domain function.\\n\\nDefinition: L{f(t)} = ∫₀∞ e⁻ˢᵗ f(t) dt.\\n\\nUseful pairs: L{1}=1/s, L{t}=1/s², and L{eᵃᵗ}=1/(s−a).")
      ],
      "computer science": [
        (["dbms", "database"], "A DBMS is software used to create, store, retrieve and manage data.\\n\\nExample: a college database stores student records. Tables contain rows (records) and columns (attributes). A primary key uniquely identifies each row."),
        (["python", "loop"], "A loop repeats a block of code.\\n\\nA for loop is useful when you know the sequence to process; a while loop repeats while a condition remains true. Example: for i in range(3): print(i) prints 0, 1 and 2."),
        (["algorithm"], "An algorithm is a finite, ordered set of steps for solving a problem.\\n\\nA good algorithm is clear, correct, finite and efficient. First identify the input, define the steps, then specify the expected output.")
      ],
      "science": [
        (["photosynthesis"], "Photosynthesis is the process by which green plants use sunlight to make glucose from carbon dioxide and water.\\n\\nWord equation: carbon dioxide + water —light/chlorophyll→ glucose + oxygen. It converts light energy into chemical energy."),
        (["newton", "force"], "Newton's second law states that net force equals mass multiplied by acceleration: F = m × a.\\n\\nIf a 2 kg object accelerates at 3 m/s², the net force is 6 N.")
      ]
    }
    for keys, answer in bank.get(subject.lower(), []):
        if any(k in q for k in keys):
            return answer + f"\\n\\nLevel: {level}. Try explaining this idea in your own words to check your understanding."
    return (f"Let's break this down at {level.lower()} level.\\n\\n"
            f"1. Identify the key term in your question.\\n"
            f"2. Connect it to a basic definition or principle from {subject}.\\n"
            f"3. Work through one small example, then check the result.\\n\\n"
            "I can give a more targeted explanation if you include the exact topic, formula, or problem statement. "
            "This prototype uses a built-in teaching knowledge base; connect a language-model API to enable broader AI answers.")

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/api/ask")
def ask():
    data = request.get_json(force=True)
    question = data.get("question", "").strip()
    subject = data.get("subject", "Mathematics")
    level = data.get("level", "Beginner")
    if not question:
        return jsonify(error="Please enter a question."), 400
    answer = tutor_reply(question, subject, level)
    with db() as con:
        con.execute("INSERT INTO chats(subject,question,answer,created_at) VALUES(?,?,?,?)",
                    (subject, question, answer, datetime.now().isoformat(timespec="seconds")))
    return jsonify(answer=answer)

@app.get("/api/stats")
def stats():
    with db() as con:
        chats = con.execute("SELECT COUNT(*) n FROM chats").fetchone()["n"]
        quizzes = con.execute("SELECT COUNT(*) n FROM quiz_results").fetchone()["n"]
        avg = con.execute("SELECT AVG(score * 100.0 / total) a FROM quiz_results WHERE total > 0").fetchone()["a"]
    return jsonify(questions=chats, quizzes=quizzes, average=round(avg or 0))

@app.post("/api/quiz")
def quiz():
    data = request.get_json(force=True)
    topic = data.get("topic", "Learning basics")
    answers = data.get("answers", [])
    key = ["b", "a", "c"]
    score = sum(1 for i, a in enumerate(answers[:3]) if i < len(key) and a == key[i])
    with db() as con:
        con.execute("INSERT INTO quiz_results(topic,score,total,created_at) VALUES(?,?,?,?)",
                    (topic, score, 3, datetime.now().isoformat(timespec="seconds")))
    return jsonify(score=score, total=3, message="Great effort! Review the explanations and try again." if score < 3 else "Excellent work — all answers are correct!")

@app.get("/health")
def health():
    return jsonify(status="ok", app="LearnMate")

if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="127.0.0.1", port=5000)
