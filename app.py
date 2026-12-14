
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# College FAQ database
faq = {
    "admission": {
        "keywords": ["admission", "apply", "application", "join", "enrollment"],
        "answer": "Currently, admissions are open. You can apply for admission now. Please contact the admission office for application details."
    },

    "placement": {
        "keywords": ["placement", "placements", "job", "company", "campus interview", "recruitment"],
        "answer": "Our college provides placement training, aptitude training and campus interviews."
    },

    "timing": {
        "keywords": ["timing", "time", "college hours", "college start", "college close"],
        "answer": "College timing is from 9:00 AM to 4:00 PM, Monday to Friday."
    },

    "fee": {
        "keywords": ["fee", "fees", "fee structure", "cost", "payment", "tuition"],
        "answer": "For fee structure details, please contact the college accounts office."
    },

    "library": {
        "keywords": ["library", "books", "reading", "borrow books"],
        "answer": "The library is open from 9:00 AM to 5:00 PM."
    },

    "course": {
        "keywords": ["course", "courses", "department", "degree", "program"],
        "answer": "Our college offers various UG and PG courses."
    },

    "exam": {
        "keywords": ["exam", "exams", "examination", "timetable", "test", "result"],
        "answer": "Exam schedules and timetables are announced by the examination department."
    },

    "holiday": {
        "keywords": ["holiday", "holidays", "leave", "vacation"],
        "answer": "Please check the official college notice board for holiday updates."
    },

    "hostel": {
        "keywords": ["hostel", "accommodation", "room", "stay"],
        "answer": "Please contact the college hostel office for accommodation details."
    },

    "transport": {
        "keywords": ["transport", "bus", "bus route", "college bus", "pickup"],
        "answer": "Please contact the transport department for bus route details."
    }
}


# Home page - GET and POST
@app.route("/", methods=["GET", "POST"])
def home():

    question = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

    return render_template("index.html", question=question)


# Chatbot API - POST JSON request
@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").lower().strip()

    if not question:
        return jsonify({"answer": "Please enter a question."})

    greetings = [
        "hi", "hello", "hey",
        "good morning", "good evening",
        "good afternoon"
    ]

    if question in greetings:
        return jsonify({
            "answer": "Hello! Welcome to College FAQ Assistant. How can I help you?"
        })

    for category, details in faq.items():

        for keyword in details["keywords"]:

            if keyword in question:
                return jsonify({
                    "answer": details["answer"]
                })

    if "thank" in question:
        return jsonify({
            "answer": "You're welcome! Happy to help you."
        })

    return jsonify({
        "answer": "I couldn't find an answer to that question. You can ask me about admissions, placements, fees, courses, exams, library, hostel or transport."
    })


if __name__ == "__main__":
    app.run(debug=True)
