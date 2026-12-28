
MAX_LENGTH = 300


def reply(ok, answer, mode, source=""):
    return {
        "ok": ok,
        "answer": answer,
        "mode": mode,
        "source": source
    }


def answer_question(question):

    question = question.strip()

    # Check empty question
    if not question:
        return reply(
            False,
            "Please type a question.",
            "error"
        )

    # Check maximum length
    if len(question) > MAX_LENGTH:
        return reply(
            False,
            "Please keep it under 300 letters.",
            "error"
        )

    # Valid question
    return reply(
        True,
        "",
        "valid"
    )
