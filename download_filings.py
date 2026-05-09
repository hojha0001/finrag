"""
download_filings.py
Run this ONCE to download sample SEC filings into data/sample/
Usage: python download_filings.py
"""
import os, urllib.request

FILINGS = [
    {
        "name": "Apple_10K_FY2023.htm",
        "url": "https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/aapl-20230930.htm",
        "company": "Apple Inc.",
    },
    {
        "name": "Microsoft_10K_FY2023.docx",
        "url": "https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/MSFT_FY23Q4_10K",
        "company": "Microsoft Corp.",
    },
    {
        "name": "Alphabet_10K_FY2023.htm",
        "url": "https://www.sec.gov/Archives/edgar/data/0001652044/000165204424000022/goog-20231231.htm",
        "company": "Alphabet Inc. (Google)",
    },
]

SAVE_DIR = os.path.join(os.path.dirname(__file__), "data", "sample")
os.makedirs(SAVE_DIR, exist_ok=True)
headers = {"User-Agent": "FinRAG-Project research@finrag.local"}

print("Downloading SEC filings...\n")
for f in FILINGS:
    path = os.path.join(SAVE_DIR, f["name"])
    if os.path.exists(path):
        print(f"Already exists: {f['name']} — skipping")
        continue
    try:
        req = urllib.request.Request(f["url"], headers=headers)
        with urllib.request.urlopen(req, timeout=30) as r:
            content = r.read()
        with open(path, "wb") as fp:
            fp.write(content)
        print(f"Downloaded: {f['name']} ({len(content)//1024} KB) <- {f['company']}")
    except Exception as e:
        print(f"Failed: {f['name']} — {e}")

print("\nDone! Files saved in: data/sample/")
print("Ab app chalao: streamlit run app.py")
