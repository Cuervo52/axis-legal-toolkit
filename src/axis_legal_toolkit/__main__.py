import argparse
from dataclasses import asdict
import json
from pathlib import Path
from . import parse_legislation, parse_judgment

def main():
    parser = argparse.ArgumentParser(description="Parse Mexican legal text")
    parser.add_argument("kind", choices=("legislation", "judgment"))
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    text = args.file.read_text(encoding="utf-8")
    result = asdict(parse_legislation(text)) if args.kind == "legislation" else parse_judgment(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
