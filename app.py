from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

# ====== QUIZ DATA (Bạn có thể chỉnh sửa câu hỏi ở đây) ======
QUESTIONS = [
    {
        "id": 1,
        "question": "Python là ngôn ngữ kiểu gì?",
        "choices": ["Biên dịch (compiled)", "Thông dịch (interpreted)", "Lắp ráp (assembly)", "Máy (machine)"],
        "answer": 1
    },
    {
        "id": 2,
        "question": "Khuôn khổ web nào là của Python?",
        "choices": ["Flask", "React", "Angular", "Vue"],
        "answer": 0
    },
    {
        "id": 3,
        "question": "HTTP là viết tắt của?",
        "choices": ["Hyperlink Transfer Tape Protocol", "HyperText Transfer Protocol", "HighText Transmission Protocol", "Hyper Transfer Text Protocol"],
        "answer": 1
    },
    {
        "id": 4,
        "question": "Câu lệnh để tạo môi trường ảo (Windows PowerShell) là gì?",
        "choices": ["python -m venv .venv", "pip install venv", "conda python venv", "python venv new"],
        "answer": 0
    },
    {
        "id": 5,
        "question": "Jinja2 dùng để làm gì trong Flask?",
        "choices": ["Kết nối CSDL", "Render HTML template", "Chạy server", "Gửi email"],
        "answer": 1
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    # Xáo trộn câu hỏi cho mỗi lần làm
    q = QUESTIONS.copy()
    random.shuffle(q)
    return render_template('quiz.html', questions=q)

@app.route('/submit', methods=['POST'])
def submit():
    # Lấy đáp án người dùng chọn
    user_answers = {}
    for q in QUESTIONS:
        key = f"q_{q['id']}"
        val = request.form.get(key)
        # Nếu bỏ trống, gán None
        user_answers[q['id']] = int(val) if val is not None else None

    # Chấm điểm
    total = len(QUESTIONS)
    correct = 0
    wrong_list = []
    detailed = []  # để hiển thị chi tiết từng câu

    # Tạo map id -> câu hỏi để tra cứu nhanh
    qmap = {q['id']: q for q in QUESTIONS}

    for qid, picked in user_answers.items():
        q = qmap[qid]
        is_correct = (picked == q['answer'])
        if is_correct:
            correct += 1
        else:
            wrong_list.append(qid)

        detailed.append({
            "id": qid,
            "question": q["question"],
            "choices": q["choices"],
            "picked": picked,
            "correct": q["answer"],
            "is_correct": is_correct
        })

    return render_template(
        'result.html',
        total=total,
        correct=correct,
        wrong=total - correct,
        wrong_list=wrong_list,
        detailed=detailed
    )

if __name__ == '__main__':
    # Chạy dev server
    app.run(host='0.0.0.0', port=5000, debug=True)
