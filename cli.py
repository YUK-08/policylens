import sys
from engine import answer_question

if len(sys.argv) < 2:
    print("Usage: python cli.py \"your question here\"")
    sys.exit(1)

question = " ".join(sys.argv[1:])
res = answer_question("data/nsut_btech.pdf", question)

if res.get("found"):
    print(f"\nClause: {res['clause']} | Page: {res['page']} | Confidence: {res['confidence']}")
    print(f"\nAnswer:\n{res['answer']}\n")
else:
    print("\nNot found in document.")
    if "error" in res:
        print(f"Error: {res['error']}")