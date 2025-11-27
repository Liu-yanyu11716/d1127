from flask import Flask, render_template, request, redirect, url_for
from scheduler import generate_schedule

app = Flask(__name__)

# 存使用者資料（簡單起見用記憶體，實務可用 DB）
subjects = []
daily_hours = {"weekday": 3, "weekend": 6}
final_schedule = {}

@app.route('/')
def index():
    return render_template('index.html', subjects=subjects, daily_hours=daily_hours)

@app.route('/add_subject', methods=['POST'])
def add_subject():
    name = request.form['name']
    exam_date = request.form['exam_date']
    hours = float(request.form['hours'])
    subjects.append({
        "name": name,
        "exam_date": exam_date,
        "hours": hours
    })
    return redirect(url_for('index'))

@app.route('/set_daily_hours', methods=['POST'])
def set_daily_hours():
    daily_hours["weekday"] = float(request.form['weekday'])
    daily_hours["weekend"] = float(request.form['weekend'])
    return redirect(url_for('index'))

@app.route('/generate')
def generate():
    global final_schedule
    final_schedule = generate_schedule(subjects, daily_hours)
    return render_template("schedule.html", schedule=final_schedule)

@app.route('/dashboard')
def dashboard():
    from datetime import date
    today = date.today().isoformat()
    today_tasks = final_schedule.get(today, [])
    return render_template("dashboard.html", today=today, tasks=today_tasks)

if __name__ == '__main__':
    app.run(debug=True)
