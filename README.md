# PolicyLens

## Run it
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Connecting the answer logic
Add `logic.py` next to `app.py` with:

    def get_answer(pdf_path, question):
        return {"answer_text": str, "clause_number": str, "page_number": int,
                "confidence": "High" or "Medium" or "Not found"}

For "Not found", the other three values are None.
Without logic.py the app runs in demo mode with sample answers.
