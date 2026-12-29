from engine import answer_question


def get_answer(pdf_path, question):
    res = answer_question(pdf_path, question)
    if res.get("found"):
        return {
            "answer_text": res.get("answer"),
            "clause_number": res.get("clause"),
            "page_number": res.get("page"),
            "confidence": res.get("confidence", "Medium"),
        }
    return {
        "answer_text": None,
        "clause_number": None,
        "page_number": None,
        "confidence": "Not found",
    }