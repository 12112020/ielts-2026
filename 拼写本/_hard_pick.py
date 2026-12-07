# -*- coding: utf-8 -*-
"""Pick rarer content words from Cambridge IELTS 4 and 5."""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(r"F:\雅思")
PDFS = [ROOT / "剑5真题.pdf", next(ROOT.glob("*4*真题*.pdf"))]
TOKEN = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)?")
VOWELS = set("aeiouy")
STOP = {
    "which", "their", "there", "these", "those", "about", "would", "could", "should",
    "other", "others", "many", "much", "most", "more", "some", "such", "only", "also",
    "into", "over", "under", "again", "both", "each", "every", "very", "even", "well",
    "people", "because", "another", "always", "never", "really", "something", "through",
    "before", "after", "where", "while", "during", "without", "within", "between",
    "however", "therefore", "although", "whether", "example", "including", "important",
    "different", "information", "students", "student", "teacher", "teachers", "school",
    "schools", "study", "studies", "learning", "question", "questions", "answer",
    "answers", "passage", "section", "cambridge", "ielts", "english", "university",
    "following", "complete", "paragraph", "paragraphs", "reading", "writing", "listening",
    "speaking", "practice", "minutes", "number", "numbers", "letter", "letters",
    "according", "however", "available", "possible", "general", "common", "several",
    "already", "usually", "sometimes", "together", "another", "become", "became",
    "around", "across", "against", "towards", "percent", "children", "family", "world",
    "water", "house", "money", "years", "year", "today", "first", "second", "third",
    "small", "large", "great", "little", "still", "might", "being", "having", "doing",
    "going", "coming", "using", "used", "make", "made", "makes", "take", "taken",
    "given", "based", "called", "known", "found", "shown", "include", "includes",
    "including", "provide", "provides", "provided", "develop", "development",
    "research", "researchers", "countries", "country", "government", "national",
    "international", "public", "social", "economic", "system", "systems", "process",
    "problem", "problems", "result", "results", "change", "changes", "increase",
    "increased", "however", "level", "levels", "group", "groups", "part", "parts",
    "form", "forms", "case", "cases", "fact", "facts", "idea", "ideas", "thing",
    "things", "human", "humans", "major", "local", "early", "later", "young",
    "better", "higher", "lower", "longer", "smaller", "larger", "rather", "quite",
    "enough", "almost", "often", "always", "never", "really", "actually", "especially",
    "particular", "particularly", "example", "examples", "instance", "therefore",
    "although", "though", "because", "since", "while", "whereas", "within", "without",
    "among", "across", "behind", "inside", "outside", "above", "below", "under",
    "after", "before", "during", "until", "about", "above", "again", "further",
    "company", "business", "market", "service", "services", "product", "products",
    "program", "programme", "programmes", "project", "projects", "report", "reports",
    "percent", "million", "billion", "thousand", "century", "history", "historical",
    "science", "scientific", "scientist", "scientists", "technology", "computer",
    "computers", "internet", "language", "languages", "culture", "cultural",
    "society", "community", "population", "environment", "environmental",
    "education", "educational", "knowledge", "experience", "information",
    "communication", "traditional", "modern", "natural", "physical", "political",
    "individual", "individuals", "personal", "private", "positive", "negative",
    "significant", "successful", "effective", "efficient", "necessary", "various",
    "similar", "specific", "special", "certain", "recent", "current", "previous",
    "following", "existing", "increasing", "growing", "living", "working",
    "including", "according", "however", "therefore", "although",
}
SUFFIX = ("tion", "sion", "ment", "ness", "ity", "ous", "ive", "ence", "ance", "ism", "ogy", "ical", "able", "ible")


def clean(text: str) -> str:
    text = text.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    text = re.sub(r"(?<=[A-Za-z])[1!](?=[A-Za-z])", "i", text)
    text = re.sub(r"(?<=[A-Za-z])0(?=[A-Za-z])", "o", text)
    return text


def skip_page(text: str) -> bool:
    low = text.lower()
    if "tapescript" in low or "recording script" in low or "answer key" in low:
        return True
    return False


def ok(w: str) -> bool:
    if w in STOP or len(w) < 7 or len(w) > 22:
        return False
    if not re.fullmatch(r"[a-z]+", w):
        return False
    if sum(c in VOWELS for c in w) == 0:
        return False
    if re.search(r"(.)\1\1", w):
        return False
    if w.endswith(("ing", "ings")) and len(w) < 9:
        return False
    return True


tf = Counter()
df = Counter()
caps = Counter()
for pdf in PDFS:
    reader = PdfReader(str(pdf))
    for page in reader.pages:
        raw = page.extract_text() or ""
        if len(raw) < 400 or skip_page(raw):
            continue
        tokens = []
        for tok in TOKEN.findall(clean(raw)):
            low = tok.lower()
            if low.endswith("'s"):
                low = low[:-2]
            tokens.append((low, tok[:1].isupper() and not tok.isupper()))
        seen = set()
        for low, is_cap in tokens:
            if not ok(low):
                continue
            tf[low] += 1
            if is_cap:
                caps[low] += 1
            seen.add(low)
        for w in seen:
            df[w] += 1

rows = []
for w, c in tf.items():
    if caps[w] / c > 0.7:
        continue
    if c > 25:
        continue
    academic = 1.4 if w.endswith(SUFFIX) else 1.0
    # rarer and longer = harder
    hard = round((1 / c) * len(w) * academic * (1.2 if df[w] == 1 else 1), 3)
    rows.append({"w": w, "tf": c, "df": df[w], "hard": hard})
rows.sort(key=lambda x: (-x["hard"], -len(x["w"]), x["w"]))
Path(r"F:\雅思\_hard_words.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
print("candidates", len(rows))
print("TOP HARD")
print("\n".join(f"{x['w']}\t{x['tf']}\t{x['hard']}" for x in rows[:40]))
print("AT 1199")
if len(rows) > 1200:
    print(rows[1199])
