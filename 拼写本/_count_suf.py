# -*- coding: utf-8 -*-
import json
from pathlib import Path

data = json.loads(Path(r"F:\雅思\_freq.json").read_text(encoding="utf-8"))
suf = ("tion", "sion", "ment", "ity", "ence", "ance", "ous", "ive", "ism", "ogy", "ics", "ical", "ship", "ware", "itis")
easy_end = ("ing", "ed", "ly")
rows = []
for w in data["words"]:
    x = w["w"]
    if len(x) < 7:
        continue
    if x.endswith(suf) or any(s in x for s in ("environ", "econom", "scien", "lingu", "pollut", "climat", "species", "carbon", "sustain", "biodiv", "infrast", "legisl", "cognit", "demograph", "immigr", "employ", "inequal", "technolog", "academ", "research", "eviden", "theor", "analys", "signific", "proport", "fluctu", "emiss", "habitat", "extinct", "nutrit", "obes", "vaccin", "surgic", "psychol", "behav", "cultur", "histor", "archae", "museu", "touris", "transp", "vehic", "urban", "rural", "povert", "welfare", "democra", "elect", "crimin", "justic", "media", "advert", "journal", "broadcast", "digit", "comput", "robot", "automat", "artific", "intell", "genet", "biolog", "chemist", "physic", "laborat", "hypothes", "statist", "survey", "sample", "factor", "impact", "policy", "global", "resourc", "energy", "recycl", "conserv", "forest", "ocean", "agricult", "irrigat", "fertil", "consum", "invest", "inflat", "unemploy", "workforc", "manag", "corpor", "financi", "market", "income", "taxat", "subsid", "populat", "migrat", "ethnic", "gender", "communit", "housing", "infras")):
        rows.append(w)
print("suffix_or_topic", len(rows))
print(", ".join(w["w"] for w in rows[:60]))
print("---tail---")
print(", ".join(w["w"] for w in rows[-30:]))
