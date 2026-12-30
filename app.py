
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# College FAQ data
faq = {
    "admission": {
        "keywords": ["admission", "apply", "application", "join", "eligibility"],
        "answer": "For admission details, please contact the college admission office. They can guide you about eligibility and application procedures."
    },

    "fees": {
        "keywords": ["fee", "fees", "payment", "scholarship", "installment"],
        "answer": "For the latest fee structure and scholarship details, please contact the college accounts office."
    },

    "courses": {
        "keywords": ["course", "courses", "department", "degree", "program"],
        "answer": "Please contact the academic office for the complete list of available courses and eligibility details."
    },

    "placements": {
        "keywords": ["placement", "job", "company", "internship", "training"],
        "answer": "Our college provides placement-related training and interview preparation. Contact the placement office for current company and placement details."
    },

    "timing": {
        "keywords": ["timing", "time", "working hours", "college hours"],
        "answer": "College working hours are 9 AM to 4 PM, Monday to Friday."
    },

    "library": {
        "keywords": ["library", "book", "books", "reading"],
        "answer": "The library is available from 9 AM to 5 PM. Contact the librarian for book borrowing details."
    },

    "hostel": {
        "keywords": ["hostel", "accommodation", "room", "food"],
        "answer": "Please contact the college hostel office for accommodation, food and fee details."
    },

    "transport": {
        "keywords": ["transport", "bus", "bus pass", "college bus"],
        "answer": "Please contact the transport office for bus routes, timings and transport fees."
    },

    "exam": {
        "keywords": ["exam", "examination", "semester", "test", "result"],
        "answer": "Please contact the examination office for exam schedules, results and related information."
    },

    "holiday": {
        "keywords": ["holiday", "leave", "working day"],
        "answer": "Please check the latest college circular or contact the college office for holiday information."
    }
}


def get_answer(question):

    question = question.lower().strip()

    # Greetings
    greetings = [
        "hi", "hello", "hey",
        "good morning", "good afternoon",
        "good evening", "good moring"
    ]

    if question in greetings:
        return "Hello! Welcome to College FAQ Assistant. How can I help you today?"

    # Thank you
    if question in ["thanks", "thank you", "thankyou"]:
        return "You're welcome! Feel free to ask me anything about our college."

    # Goodbye
    if question in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a great day!"

    # Find matching FAQ
    for category in faq.values():

        for keyword in category["keywords"]:

            if keyword in question:
                return category["answer"]

    # Unknown question
    return "I do not know. Please contact the college office."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "answer": "Please enter a question."
        }), 400

    answer = get_answer(question)

    return jsonify({
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)
