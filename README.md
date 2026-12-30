# PolicyLens

**Decode the Boring — ask your college's exam policy in plain language, get the answer with the exact clause it came from.**

🔗 **Live app:** https://policylens-du50.onrender.com 

🎥 **Demo video:** https://drive.google.com/file/d/1nmHrVi563o580QlRQwmIfkKHxnDUrjih/view?usp=sharing 

📊 **Final presentation:** https://drive.google.com/file/d/1J2w8QXKhFUBihPn-mShdDB01fzsiC3p2/view?usp=sharing  

📄 **Contribution note:** See `CONTRIBUTION.md` in this repository

Built for **CodeSolstice 2026** by **Team WebForge** (Syon Sabnani & Yukta Kala).

## What it does

Students sign rules they've never read. Exam policies live in 20+ page PDFs written in legal-administrative language. PolicyLens:

1. **Upload** a college regulation PDF
2. **Ask** a plain-language question (e.g. "Can I withdraw from a semester on medical grounds?")
3. **Get** a direct answer + the exact clause number + page number + confidence level
4. If the policy doesn't cover the question, it says **"Not found in document"** instead of guessing

## Core pipeline

1. **Extract** — PyMuPDF reads PDF text page by page
2. **Split** — regex-based splitting into sections, sub-clauses and tables
3. **Match** — weighted keyword + phrase matching with boost terms
4. **Cite** — answer shown with clause ID, page number, confidence flag

## Tech stack

- Backend: Python + Flask
- PDF extraction: PyMuPDF
- Frontend: Flask templates
- Deployment: Render
- No vector database needed for the MVP

## AI disclosure

The MVP uses a deterministic retrieval-and-citation pipeline (no LLM-generated content). Every answer is grounded in an extracted clause with its page number. If a future version adds LLM phrasing, it will only rephrase retrieved text and will be disclosed.

## Team

- **Syon Sabnani** — PDF extraction, section splitting, matching logic, citation & confidence output
- **Yukta Kala** — Flask routes, HTML templates, CSS design, PDF validation & error handling

## Run locally

```bash
pip install -r requirements.txt
python app.py