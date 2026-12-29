import re
import pymupdf

PDF_PATH = "data/nsut_btech.pdf"

STOPWORDS = {
    "what", "is", "are", "the", "a", "an", "of", "to", "in", "on", "for",
    "if", "i", "my", "can", "could", "do", "does", "will", "would", "how",
    "when", "where", "which", "and", "or", "from", "with", "at", "by",
    "about", "be", "been", "this", "that", "these", "those", "it", "its",
    "am", "have", "has", "had", "was", "were", "there", "here", "not", "no"
}

BOOST_TERMS = ["cgpa", "sgpa", "attendance", "withdrawal", "fail", "grade", "computation", "detention", "honours", "duration", "span", "maximum", "minimum"]


def extract_pages(pdf_path):
    doc = pymupdf.open(pdf_path)
    pages = []
    for i, page in enumerate(doc):
        if i < 2:  # skip cover + TOC
            continue
        pages.append({"page": i + 1, "text": page.get_text("text")})
    doc.close()
    return pages


def split_sections_and_clauses(pages):
    chunks = []
    section_pattern = re.compile(r'(?m)^\s*(\d{1,2})\.\s+([A-Z][A-Z /&\-()]{5,}.*)$')
    clause_pattern = re.compile(r'(?m)^\s*(\d+\.\d+)\.?\s+')
    table_pattern = re.compile(r'(?im)^\s*Table\s+(\d+)\s*[:.\-]?\s*(.*)')

    for p in pages:
        text = p["text"]

        sec_matches = list(section_pattern.finditer(text))
        cl_matches = list(clause_pattern.finditer(text))

        all_bounds = sorted(set([m.start() for m in sec_matches] + [m.start() for m in cl_matches] + [len(text)]))

        for idx, m in enumerate(sec_matches):
            start = m.start()
            nexts = [b for b in all_bounds if b > start]
            end = nexts[0] if nexts else len(text)
            chunks.append({
                "clause_id": m.group(1) + ".",
                "page": p["page"],
                "text": text[start:end].strip(),
                "type": "section"
            })

        for idx, m in enumerate(cl_matches):
            start = m.start()
            nexts = [b for b in all_bounds if b > start]
            end = nexts[0] if nexts else len(text)
            chunks.append({
                "clause_id": m.group(1),
                "page": p["page"],
                "text": text[start:end].strip(),
                "type": "clause"
            })

        for m in table_pattern.finditer(text):
            chunks.append({
                "clause_id": f"Table {m.group(1)}",
                "page": p["page"],
                "text": m.group(0).strip(),
                "type": "table"
            })

    return chunks


def tokenize(text):
    words = re.findall(r'[a-zA-Z]+', text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 2]


def clean_text(text):
    """Normalize messy PDF whitespace into clean readable text."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " ".join(lines)


def match_question(question, chunks):
    q_lower = question.lower().strip()
    q_tokens = set(tokenize(question))

    important = set()
    for w in q_tokens:
        if w in BOOST_TERMS or len(w) > 4:
            important.add(w)

    candidates = []
    for c in chunks:
        text_lower = c["text"].lower()
        c_tokens = set(tokenize(c["text"]))
        overlap = q_tokens & c_tokens
        score = 0.0

        q_phrases = [p.strip() for p in re.split(r'[^\w\s]', q_lower) if len(p.split()) >= 2]
        for phrase in q_phrases:
            if phrase and phrase in text_lower:
                score += 5.0

        exact_matches = set()
        for w in q_tokens:
            if w in text_lower:
                score += 3.0
                exact_matches.add(w)

        score += len(overlap) * 0.5

        for term in BOOST_TERMS:
            if term in q_lower and term in text_lower:
                score += 2.0

        if c["type"] == "clause":
            score += 0.25

        score -= len(c["text"]) * 0.0001

        if "honours" in q_lower and ("honours" in text_lower or "8.50" in text_lower):
            score += 5.0
        if "duration" in q_lower and ("span" in text_lower or "seven years" in text_lower):
            score += 5.0
        if "maximum" in q_lower and "maximum" in text_lower:
            score += 1.5

        candidates.append({
            "chunk": c,
            "score": round(score, 4),
            "length": len(c["text"]),
            "exact_matches": exact_matches
        })

    candidates.sort(key=lambda x: (-x["score"], x["length"], 0 if x["chunk"]["type"] == "clause" else 1))
    best = candidates[0] if candidates else None

    if best is None or best["score"] < 2 or len(best["exact_matches"] & important) == 0:
        return {"found": False}

    confidence = "High" if best["score"] >= 6 else "Medium" if best["score"] >= 3 else "Low"
    return {
        "found": True,
        "answer": best["chunk"]["text"],
        "clause": best["chunk"]["clause_id"],
        "page": best["chunk"]["page"],
        "confidence": confidence,
        "score": best["score"],
        "type": best["chunk"]["type"]
    }


def answer_question(pdf_path, question):
    try:
        pages = extract_pages(pdf_path)
        if not pages:
            return {"found": False, "error": "PDF has no readable pages."}

        chunks = split_sections_and_clauses(pages)
        if not chunks:
            return {"found": False, "error": "No clauses or tables found in PDF."}

        result = match_question(question, chunks)
        if result.get("found") and "answer" in result:
            result["answer"] = clean_text(result["answer"])
        return result

    except Exception as e:
        return {"found": False, "error": f"Failed to process document: {str(e)}"}