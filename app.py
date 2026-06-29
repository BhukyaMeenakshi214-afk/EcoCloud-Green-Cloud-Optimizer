from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    conn = sqlite3.connect('ecocloud.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT cpu, memory, disk, timestamp FROM metrics ORDER BY id DESC LIMIT 1"
    )
    data = cursor.fetchone()

    conn.close()

    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
