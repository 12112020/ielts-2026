# -*- coding: utf-8 -*-
import json
from pathlib import Path

data = json.loads(Path(r"F:\雅思\_freq.json").read_text(encoding="utf-8"))
junk = {
    "going", "having", "looking", "later", "taking", "making", "coming", "moving",
    "playing", "working", "johnson", "herself", "follows", "anyone", "please",
    "single", "light", "close", "night", "break", "enjoy", "remember", "together",
    "outside", "inside", "circle", "booking", "parking", "village", "clothes",
    "season", "tutor", "sally", "peter", "boswell", "wessex", "canterbury",
    "missouri", "phillip", "arthur", "undersround", "railwa", "receptionist",
    "customer", "optional", "ordinary", "original", "walking", "telling",
    "something", "anything", "everything", "someone", "another", "however",
    "already", "almost", "enough", "really", "quite", "rather", "usually",
    "sometimes", "always", "never", "often", "still", "even", "just", "very",
    "being", "doing", "getting", "using", "having", "during", "within",
    "without", "before", "after", "where", "which", "about", "would", "could",
    "should", "there", "their", "these", "those", "other", "others", "every",
    "first", "second", "third", "because", "people", "world", "water", "house",
    "family", "money", "today", "little", "point", "start", "clear", "order",
    "basic", "right", "wrong", "small", "large", "young", "early", "great",
    "good", "best", "better", "high", "long", "short", "need", "want", "look",
    "find", "help", "show", "make", "come", "take", "give", "think", "know",
    "mean", "seem", "become", "called", "based", "example", "different",
    "important", "possible", "available", "general", "common", "major", "many",
    "much", "most", "more", "some", "such", "only", "also", "into", "over",
    "under", "again", "both", "each", "than", "then", "them", "they", "this",
    "that", "with", "from", "have", "were", "your", "been", "what", "when",
    "will", "does", "done", "part", "place", "places", "number", "group",
    "study", "school", "schools", "student", "students", "teacher", "teachers",
    "learn", "learned", "learning", "class", "classes", "course", "courses",
    "child", "children", "parents", "parent", "least", "reason", "reasons",
    "view", "views", "book", "books", "type", "types", "street", "future",
    "living", "middle", "either", "until", "beyond", "difficult", "popular",
    "opinion", "activity", "modern", "result", "results", "period", "known",
    "several", "generally", "related", "situation", "personal", "experience",
    "field", "sense", "problem", "problems", "further", "themselves", "areas",
    "interest", "interested", "present", "material", "materials", "beginning",
    "country", "countries", "support", "amount", "previous", "level", "levels",
    "change", "changes", "useful", "particularly", "response", "centre",
    "center", "single", "light", "later", "making", "taking", "looking",
    "going", "having", "please", "night", "enjoy", "remember", "anyone",
    "follows", "herself", "johnson", "together", "outside", "inside",
}
words = []
for w in data["words"]:
    x = w["w"]
    if x in junk or x.endswith("ly") or len(x) < 6:
        continue
    if not any(v in x for v in "aeiou"):
        continue
    words.append(w)
words = words[:900]
Path(r"F:\雅思\_words900.txt").write_text(
    "\n".join(f"{w['w']}\t{w['tf']}\t{w['df']}" for w in words), encoding="utf-8"
)
print("kept", len(words))
print("D1", ", ".join(w["w"] for w in words[:30]))
print("D15", ", ".join(w["w"] for w in words[420:450]))
print("D30", ", ".join(w["w"] for w in words[870:900]))
bad = ("customer", "receptionist", "phillip", "arthur", "missouri", "undersround",
       "railwa", "multiple", "marks", "addresses", "sally", "peter", "boswell",
       "wessex", "canterbury", "china edition", "united states", "south africa",
       "royal society", "success seminar", "holiday", "optional", "ordinary",
       "walking holidays", "booking", "teller", "desktop", "james", "college")
ph = [p for p in data["phrases"] if not any(b in p["p"] for b in bad) and len(p["p"]) > 10]
print("phrases", len(ph))
print(" | ".join(p["p"] for p in ph[:40]))
