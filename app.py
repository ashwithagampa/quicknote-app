from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()

    c.execute('''
    CREATE TABLE IF NOT EXISTS notes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT NOT NULL
    )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/save_note', methods=['POST'])
def save_note():
    data = request.get_json()
    note = data['note']

    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute("INSERT INTO notes(text) VALUES(?)", (note,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Saved"})


@app.route('/get_notes')
def get_notes():
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = c.fetchall()
    conn.close()

    return jsonify(notes)


if __name__ == "__main__":
    app.run(debug=True)