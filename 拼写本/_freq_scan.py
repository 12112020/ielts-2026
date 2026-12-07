# -*- coding: utf-8 -*-
"""High-frequency words from Cambridge IELTS 4 and 5 reading, writing task 2, and listening sections 3-4."""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(r"F:\雅思")
PDFS = [ROOT / "剑5真题.pdf", next(ROOT.glob("*4*真题*.pdf"))]

META = {
    "question", "questions", "answer", "answers", "passage", "passages", "section", "sections",
    "listening", "reading", "writing", "speaking", "choose", "following", "below", "above",
    "word", "words", "number", "numbers", "box", "boxes", "chart", "diagram", "label", "labels",
    "complete", "notes", "summary", "paragraph", "paragraphs", "letter", "letters", "sheet",
    "task", "test", "tests", "cambridge", "ielts", "page", "pages", "candidate", "candidates",
    "heading", "headings", "statement", "statements", "option", "options", "correct", "incorrect",
    "true", "false", "match", "matches", "list", "lists", "sentence", "sentences", "ending",
    "endings", "title", "titles", "write", "writes", "written", "spend", "minutes", "which",
    "contradicts", "contradict", "agrees", "agree", "disagrees", "disagree", "relevant",
    "topic", "topics", "tasks", "completion", "please", "score", "scores", "comment",
    "comments", "according", "choice", "choices", "contains", "describe", "described",
    "explain", "explained", "suggest", "suggested", "mention", "mentioned", "refers",
    "following", "statements", "claims", "writer", "information", "correct", "incorrect",
    "notgiven", "yes", "boxes", "letters", "paragraphs", "headings", "features",
    "your", "from", "with", "that", "this", "have", "were", "been", "they", "their", "there",
    "about", "more", "than", "each", "only", "using", "given", "phrase", "phrases", "sample",
    "copyright", "contents", "introduction", "examiner", "exam", "practice", "module",
    "statements", "agree", "disagrees", "claims", "writer", "information", "features",
    "correct", "letter", "letters", "boxes", "flowchart", "flow-chart", "table", "tables",
}
BASIC = {
    "the", "and", "for", "that", "this", "with", "from", "have", "has", "had", "was", "were",
    "are", "been", "being", "their", "they", "them", "then", "than", "into", "over", "also",
    "can", "could", "would", "should", "may", "might", "will", "not", "but", "you", "your",
    "our", "his", "her", "she", "him", "its", "who", "what", "when", "where", "how", "which",
    "these", "those", "some", "any", "all", "most", "many", "much", "more", "other", "such",
    "only", "just", "like", "make", "made", "get", "got", "use", "used", "new", "old", "good",
    "very", "even", "still", "back", "well", "way", "time", "year", "years", "day", "days",
    "people", "person", "man", "men", "woman", "women", "life", "world", "part", "place",
    "come", "came", "take", "took", "taken", "give", "gave", "given", "know", "think", "thought",
    "say", "said", "need", "want", "because", "while", "after", "before", "between", "without",
    "again", "another", "every", "each", "both", "often", "always", "now", "one", "two", "three",
    "first", "second", "also", "into", "through", "during", "where", "when", "there", "here",
    "been", "being", "does", "did", "done", "doing", "will", "would", "could", "should",
    "much", "many", "other", "others", "same", "different", "own", "able", "just", "than",
    "then", "them", "they", "this", "that", "with", "from", "have", "were", "your", "about",
    "which", "their", "there", "these", "those", "some", "into", "also", "more", "most",
    "such", "only", "over", "under", "after", "before", "between", "among", "within",
    "however", "therefore", "although", "though", "whether", "because", "while", "since",
    "example", "examples", "including", "include", "includes", "called", "call", "using",
    "used", "use", "make", "made", "makes", "become", "became", "seems", "seem", "look",
    "find", "found", "keep", "help", "show", "shown", "given", "following", "based",
    "important", "possible", "likely", "available", "different", "similar", "various",
    "number", "numbers", "group", "groups", "part", "parts", "form", "forms", "case",
    "fact", "facts", "idea", "ideas", "thing", "things", "something", "anything",
    "human", "humans", "general", "common", "major", "main", "high", "low", "large",
    "small", "long", "short", "early", "late", "young", "best", "better", "great",
    "well", "still", "even", "often", "usually", "already", "almost", "enough", "quite",
    "rather", "really", "around", "across", "against", "towards", "toward", "per", "cent",
    "percent", "figure", "figures", "see", "ref", "yes", "etc", "via", "mrs", "professor",
    "children", "child", "school", "schools", "study", "studies", "parents", "parent",
    "least", "reasons", "reason", "views", "view", "books", "book", "types", "type",
    "clear", "money", "sometimes", "today", "little", "point", "points", "start",
    "middle", "either", "please", "street", "playing", "worked", "working", "living",
    "future", "order", "times", "basic", "object", "understand", "allowed", "beyond",
    "until", "difficult", "popular", "opinion", "activity", "activities", "modern",
    "result", "results", "period", "means", "known", "several", "generally", "third",
    "related", "situation", "situations", "personal", "experience", "field", "sense",
    "problem", "problems", "course", "courses", "water", "food", "house", "family",
    "families", "world", "people", "because", "another", "always", "never", "really",
    "something", "anything", "everything", "someone", "around", "still", "every",
    "right", "wrong", "left", "next", "last", "first", "second", "small", "large",
    "young", "older", "early", "late", "high", "higher", "lower", "long", "short",
    "good", "best", "better", "great", "able", "need", "needs", "want", "wants",
    "look", "looks", "find", "found", "help", "helps", "show", "shows", "make",
    "makes", "made", "used", "using", "come", "came", "take", "taken", "give",
    "given", "think", "thinks", "thought", "believe", "seems", "become", "became",
    "called", "based", "including", "include", "following", "example", "however",
    "therefore", "although", "whether", "during", "without", "within", "between",
    "among", "through", "before", "after", "where", "which", "their", "there",
    "these", "those", "about", "would", "could", "should", "might", "other",
    "others", "many", "much", "most", "more", "some", "such", "only", "also",
    "into", "over", "under", "again", "both", "each", "every", "very", "even",
    "well", "back", "down", "just", "like", "than", "then", "them", "they",
    "this", "that", "with", "from", "have", "were", "your", "been", "being",
    "does", "done", "will", "what", "when", "your", "have", "has", "had",
    "students", "student", "teachers", "teacher", "learning", "learn", "learned",
    "classes", "class", "reading", "writing", "speaking", "listening", "answer",
    "answers", "question", "questions", "passage", "section", "choose", "complete",
    "below", "above", "following", "words", "number", "letters", "paragraph",
    "summary", "notes", "chart", "table", "diagram", "heading", "statement",
    "correct", "incorrect", "information", "features", "given", "write", "spend",
    "minutes", "candidate", "examiner", "practice", "module", "pages", "page",
    "cambridge", "ielts", "english", "university", "press", "copyright",
}
TOKEN = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)?")
VOWELS = set("aeiouy")


def clean(text: str) -> str:
    text = text.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    text = re.sub(r"(?<=[A-Za-z])[1!](?=[A-Za-z])", "i", text)
    text = re.sub(r"(?<=[A-Za-z])0(?=[A-Za-z])", "o", text)
    return text


def skip_page(text: str) -> bool:
    low = text.lower()
    if "tapescript" in low or "recording script" in low:
        return True
    if "how is ielts scored" in low or "interpret your score" in low or "marking the practice" in low:
        return True
    if "nine-band" in low or "acceptable score" in low or "band 9" in low and "band 8" in low:
        return True
    if low.count("answer key") > 0:
        return True
    return False


def keep_page(text: str) -> bool:
    if len(text) < 500 or skip_page(text):
        return False
    low = text.lower()[:240]
    if "contents" in low and "introduction" in low:
        return False
    return True


def ok_word(w: str) -> bool:
    if w in META or w in BASIC:
        return False
    if len(w) < 5 or len(w) > 22:
        return False
    if not re.fullmatch(r"[a-z]+(?:-[a-z]+)?", w):
        return False
    letters = w.replace("-", "")
    if sum(c in VOWELS for c in letters) == 0:
        return False
    if re.search(r"(.)\1\1", letters):
        return False
    return True


tf = Counter()
df = Counter()
caps = Counter()
bigram_tf = Counter()
bigram_df = Counter()
kept_pages = 0

for pdf in PDFS:
    reader = PdfReader(str(pdf))
    for page in reader.pages:
        raw = page.extract_text() or ""
        if not keep_page(raw):
            continue
        kept_pages += 1
        tokens = []
        for tok in TOKEN.findall(clean(raw)):
            low = tok.lower()
            if low.endswith("'s"):
                low = low[:-2]
            tokens.append((low, tok[:1].isupper() and not tok.isupper()))
        seen = set()
        seen_bi = set()
        prev = None
        for low, is_cap in tokens:
            if ok_word(low):
                tf[low] += 1
                if is_cap:
                    caps[low] += 1
                seen.add(low)
                if prev:
                    pair = (prev, low)
                    bigram_tf[pair] += 1
                    seen_bi.add(pair)
                prev = low
            else:
                prev = None
        for w in seen:
            df[w] += 1
        for pair in seen_bi:
            bigram_df[pair] += 1

words = []
for w, c in tf.most_common():
    d = df[w]
    if d < 2 or c < 3:
        continue
    if caps[w] / c > 0.65:
        continue
    score = round(d * (c ** 0.5) * (len(w) / 6), 2)
    words.append({"w": w, "tf": c, "df": d, "score": score})
words.sort(key=lambda x: (-x["score"], -x["df"], -x["tf"], x["w"]))

phrases = []
for pair, c in bigram_tf.most_common():
    d = bigram_df[pair]
    if c < 2:
        continue
    a, b = pair
    if a in words or b in words or True:
        phrases.append({"p": f"{a} {b}", "tf": c, "df": d})

out = {"pages": kept_pages, "words": words, "phrases": phrases}
Path(r"F:\雅思\_freq.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print("pages", kept_pages, "words", len(words), "phrases", len(phrases))
print("TOP")
print("\n".join(f"{x['w']}\t{x['tf']}\t{x['df']}\t{x['score']}" for x in words[:100]))
print("MID")
print("\n".join(f"{x['w']}\t{x['tf']}\t{x['df']}\t{x['score']}" for x in words[400:460]))
print("PHRASES")
print("\n".join(f"{x['p']}\t{x['tf']}\t{x['df']}" for x in phrases[:60]))
