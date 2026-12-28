"""Fetch the latest public catalog summary from kaquanbijia.com/llms.txt."""

import urllib.request
from pathlib import Path

LLMS_URL = "https://www.kaquanbijia.com/llms.txt"
OUT_FILE = Path(__file__).resolve().parent / "LLMS_SNAPSHOT.md"


def main() -> None:
    req = urllib.request.Request(LLMS_URL, headers={"User-Agent": "kaquanbijia-readme-sync/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        text = resp.read().decode("utf-8")
    OUT_FILE.write_text(text, encoding="utf-8")
    print(f"Synced {len(text)} chars -> {OUT_FILE}")


if __name__ == "__main__":
    main()
