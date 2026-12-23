import re
from bs4 import BeautifulSoup

html = open("raw/card_a.html", encoding="utf-8").read()
soup = BeautifulSoup(html, "html.parser")

matches = soup.find_all(string=re.compile("dining", re.IGNORECASE))
print("Found", len(matches), "matches\n")

for text in matches:
    tag = text.parent
    print("TAG:  ", tag.name)
    print("CLASS:", tag.get("class"))
    print("TEXT: ", text.strip()[:200])
    print("-" * 40)

print("\n===== Walking up from the dining heading =====")
heading = soup.find(string=re.compile("ON DINING", re.IGNORECASE))
node = heading.parent

for level in range(1, 6):
    node = node.parent
    print(f"\nLEVEL {level}: <{node.name}>")
    print(node.get_text(" ", strip=True)[:300])

print("\n===== All h3 headings =====")
for h in soup.find_all("h3"):
    print(repr(h.get_text(" ", strip=True)))
