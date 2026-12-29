"""Stand-in until Syon's logic.py is added. These are fixed sample values, not a real search."""


def get_answer(pdf_path, question):
    if "refund" in question.lower():
        return {"answer_text": None, "clause_number": None,
                "page_number": None, "confidence": "Not found"}
    return {"answer_text": "There are no supplementary exams. If you fail a course, "
                           "you have to register for it again.",
            "clause_number": "12.3", "page_number": 19, "confidence": "High"}
