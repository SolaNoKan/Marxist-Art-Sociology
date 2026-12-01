import os
import re
import urllib.request
import pymupdf

BASE_DIR = r"."
SRC_DIR = os.path.join(BASE_DIR, "sources")
os.makedirs(SRC_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0"}

FILES = [
    ("Huberman_Minns_EEH_2007.pdf", "https://personal.lse.ac.uk/minns/Huberman_Minns_EEH_2007.pdf"),
    ("Goetzmann_et_al_2011_Art_and_Money_WP.pdf", "https://depot.som.yale.edu/icf/papers/fileuploads/2426/original/2011_ICF_WPS_Art_and_Money_-_Goetzmann.pdf"),
    ("NEA_2008_SPPA.pdf", "https://www.arts.gov/sites/default/files/2008-SPPA.pdf"),
    ("CarnegieHall_Jazz_History.pdf", "https://www.carnegiehall.org/-/media/CarnegieHall/Files/PDFs/Education/Educators/Link-Up/The-Orchestra-Swings/New-York-City/LU-Orchestra-Swings-Jazz-Artists-at-Carnegie-Hall.pdf"),
]


def download_file(url: str, dest: str):
    req = urllib.request.Request(url, headers=HEADERS)
    data = urllib.request.urlopen(req, timeout=45).read()
    with open(dest, "wb") as f:
        f.write(data)
    print(f"Downloaded {os.path.basename(dest)} ({len(data):,} bytes)")


def main():
    for fname, url in FILES:
        dest = os.path.join(SRC_DIR, fname)
        download_file(url, dest)

    # MIDiA press release
    m_url = "https://www.midiaresearch.com/press-releases/global-recorded-music-revenues-reach-362-billion-in-2024-amid-slower-growth"
    req = urllib.request.Request(m_url, headers=HEADERS)
    raw_html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", errors="ignore")
    no_script = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw_html, flags=re.S | re.I)
    clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", no_script)).strip()
    midia_path = os.path.join(SRC_DIR, "MIDiA_2024_Recorded_Music_Press_Release.txt")
    with open(midia_path, "w", encoding="utf-8") as f:
        f.write(f"Source URL: {m_url}\n\n{clean}\n")
    print(f"Saved {os.path.basename(midia_path)} ({len(clean):,} chars)")

    # Extract key pages verbatim to EXTRACTED_TABLES_VERBATIM.md
    out_md = os.path.join(SRC_DIR, "EXTRACTED_TABLES_VERBATIM.md")
    lines = ["# Verbatim Extracted Primary Source Tables\n"]

    def dump_pages(pdf_name, page_nums, label):
        doc = pymupdf.open(os.path.join(SRC_DIR, pdf_name))
        lines.append(f"\n## {label} (`{pdf_name}`, total pages={len(doc)})\n")
        for p in page_nums:
            if 1 <= p <= len(doc):
                lines.append(f"\n### PDF Page {p}\n```text\n{doc[p-1].get_text('text')}\n```\n")

    dump_pages("Huberman_Minns_EEH_2007.pdf", [10, 11, 12], "Huberman & Minns (2007) Table 3")
    dump_pages("Goetzmann_et_al_2011_Art_and_Money_WP.pdf", [12, 14, 15, 25, 26, 27, 28, 29, 30, 31, 32], "Goetzmann, Renneboog & Spaenjers (2011) Tables 1-6")
    dump_pages("NEA_2008_SPPA.pdf", [22, 23, 30, 31, 35, 36], "NEA 2008 SPPA Education Tables (Figures 3-2, 3-11, 3-14)")
    dump_pages("CarnegieHall_Jazz_History.pdf", [1], "Carnegie Hall Jazz History")

    idx = clean.find("36.2 billion")
    excerpt = clean[max(0, idx - 200):idx + 2800] if idx != -1 else clean[:2500]
    lines.append(f"\n## MIDiA Research 2024 Recorded Music Press Release\n```text\n{excerpt}\n```\n")

    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {out_md} ({os.path.getsize(out_md):,} bytes)")


if __name__ == "__main__":
    main()
