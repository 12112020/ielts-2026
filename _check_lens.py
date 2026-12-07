import re
from pathlib import Path
t = Path(r"F:\雅思2026\口语练习.html").read_text(encoding="utf-8")
p3 = t.split('id="part3"')[1]
answers = re.findall(r'<p class="a">(.*?)</p>', p3, re.S)
print("p3 count", len(answers))
for i, a in enumerate(answers):
    print(i + 1, len(a.split()))
p2 = t.split('id="part2"')[1].split('id="part3"')[0]
a2 = re.findall(r'<p class="a">(.*?)</p>', p2, re.S)
print("p2", [len(a.split()) for a in a2])
