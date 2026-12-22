import sys
from pathlib import Path
import requests

url = sys.argv[1]                      # 1st thing after the script name: the URL
out = Path("raw") / sys.argv[2]        # 2nd thing: the file name to save as

headers = {"User-Agent": "whichcard personal learning project"}
resp = requests.get(url, headers=headers, timeout=10)

print("Status:", resp.status_code)     # 200 = OK, 403 = blocked, 404 = wrong URL
print("Size:", len(resp.text), "characters")
resp.raise_for_status()                # stops with an error if status isn't OK

out.parent.mkdir(exist_ok=True)        # makes the raw/ folder if it's missing
out.write_text(resp.text, encoding="utf-8")
print("Saved to", out)