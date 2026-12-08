import argparse
import json
from pathlib import Path

from .extractor import (
    extract_gps,
    extract_sk42,
    extract_gsk2011,
    extract_mgrs,
)


def main():
    parser = argparse.ArgumentParser(
        description="Extract coordinates from text using regular expressions."
    )

    parser.add_argument(
        "file",
        type=Path,
        help="Path to the input text file",
    )

    args = parser.parse_args()

    try:
        text = args.file.read_text(encoding="utf-8")
    except FileNotFoundError:
        parser.error(f"File not found: {args.file}")
    except OSError as error:
        parser.error(f"Cannot read file: {error}")

    result = {
        "gps": extract_gps(text),
        "sk42": extract_sk42(text),
        "gsk2011": extract_gsk2011(text),
        "mgrs": extract_mgrs(text),
    }

    print(json.dumps(result, ensure_ascii=False, indent=4))


if __name__ == "__main__":
    main()