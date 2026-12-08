"""Count possible PII patterns in a local UTF-8 text file."""
import argparse
import re
from pathlib import Path

PATTERNS = {
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "phone": r"\b\d{3}[-.]\d{3}[-.]\d{4}\b",
}

def scan(text):
    return {name: len(re.findall(pattern, text)) for name, pattern in PATTERNS.items()}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    for name, count in scan(args.file.read_text(encoding="utf-8")).items():
        print(f"{name}: {count} possible matches")
