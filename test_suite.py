from engine import answer_question

tests = [
    "Can I withdraw from a semester on medical grounds?",
    "What happens if I fail a course?",
    "How is CGPA calculated?",
    "Can I get a fee refund?",
    "What is the attendance policy?",
    "Can I change my branch?",
    "What is the minimum CGPA for honours?",
    "Can I get a supplementary exam?",
    "What is the maximum duration of the B.Tech programme?"
]

for q in tests:
    res = answer_question("data/nsut_btech.pdf", q)
    print(f"\nQ: {q}")
    if res.get("found"):
        print(f"[{res['type']}] {res['clause']} | Page {res['page']} | Conf: {res['confidence']} | Score: {res['score']}")
    else:
        print("Not found in document.")