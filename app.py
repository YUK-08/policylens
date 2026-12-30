import os
import re
import uuid

import pymupdf
from flask import Flask, abort, redirect, render_template, request, send_file, url_for

try:
    from logic import get_answer  # Syon's file: logic.py
    DEMO_MODE = False
except ModuleNotFoundError as error:
    if error.name != "logic":
        raise  # logic.py exists but one of its libraries is missing
    from dummy_logic import get_answer
    DEMO_MODE = True

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB
UPLOAD_FOLDER = os.path.join(app.root_path, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def pdf_path(doc_id):
    """Return the saved PDF's path, or None if the id is invalid or the file is gone."""
    if not re.fullmatch(r"[0-9a-f]{32}", doc_id):
        return None
    path = os.path.join(UPLOAD_FOLDER, doc_id + ".pdf")
    return path if os.path.exists(path) else None


def home(error=None, status=200, **values):
    return render_template("index.html", error=error, demo=DEMO_MODE, **values), status


def pdf_problem(path):
    """Return a message if the PDF cannot be searched, else None."""
    try:
        with pymupdf.open(path) as doc:
            if doc.needs_pass:
                return "This PDF is password protected. Please upload an unlocked copy."
            if not any(page.get_text().strip() for page in doc):
                return "No text found. This looks like a scanned PDF, which we cannot read yet."
    except Exception:
        app.logger.exception("could not open PDF")
        return "This PDF seems to be damaged. Please try another file."
    return None


@app.route("/")
def index():
    return home()


@app.route("/document/<doc_id>")
def document(doc_id):
    """Show the uploaded PDF in the browser."""
    path = pdf_path(doc_id)
    if not path:
        abort(404)
    return send_file(path, mimetype="application/pdf")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "GET":
        return redirect(url_for("index"))
    file = request.files.get("pdf")
    if not file or not file.filename:
        return home("Please choose a PDF file.", 400)
    is_pdf = file.filename.lower().endswith(".pdf") and file.stream.read(5) == b"%PDF-"
    file.stream.seek(0)
    if not is_pdf:
        return home("That file is not a PDF.", 400)
    doc_id = uuid.uuid4().hex
    path = os.path.join(UPLOAD_FOLDER, doc_id + ".pdf")
    file.save(path)
    problem = pdf_problem(path)
    if problem:
        os.remove(path)
        return home(problem, 400)
    return home(doc_id=doc_id, filename=file.filename)


@app.route("/ask", methods=["GET", "POST"])
def ask():
    if request.method == "GET":
        return redirect(url_for("index"))
    doc_id = request.form.get("doc_id", "")
    filename = request.form.get("filename", "")
    question = request.form.get("question", "").strip()
    path = pdf_path(doc_id)
    if not path:
        return home("Please upload your PDF again.", 400)
    if not question:
        return home("Please type a question.", 400, doc_id=doc_id, filename=filename)
    try:
        result = get_answer(path, question)
    except Exception:
        app.logger.exception("get_answer failed")
        return home("Could not read an answer from this PDF. Please try another question or file.",
                    500, doc_id=doc_id, filename=filename)
    return render_template("result.html", result=result, question=question,
                           doc_id=doc_id, filename=filename, demo=DEMO_MODE)


@app.errorhandler(413)
def too_large(_error):
    return home("That file is too big. The limit is 10 MB.", 413)


@app.errorhandler(404)
def not_found_page(_error):
    return home("That page does not exist.", 404)


if __name__ == "__main__":
    app.run(debug=True)
