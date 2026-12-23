import re
from bs4 import BeautifulSoup

REWARD_PATTERN = re.compile(r"^(\d+(?:\.\d+)?)%\s+(?:ON|IN)\s+(.+)$", re.IGNORECASE)



def parse_rewards(html):
    """Take a page's HTML, return a list of reward dictionaries."""
    soup = BeautifulSoup(html, "html.parser")
    rules = []

    for h3 in soup.find_all("h3"):
        text = h3.get_text(" ", strip=True)
        match = REWARD_PATTERN.match(text)
        
        if match:
            rate = match.group(1)
            category = match.group(2)
            rate = float(rate)*100
            rate = round(rate)
            rules.append({
                "rate_bps": rate,
                "raw_category": category,
        }) 

    return rules


if __name__ == "__main__":
    html = open("raw/card_a.html", encoding="utf-8").read()
    rules = parse_rewards(html)
    print(f"Found {len(rules)} rules")
    for rule in rules:
        print(rule)