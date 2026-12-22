import sys
from pathlib import Path


def main():
    try:
        entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    except OSError as error:
        print(f"Warning: could not read entry.txt: {error}", file=sys.stderr)
        return

    print("The Funniest One-Line Excuse for Wearing Pajamas All Day")
    print("A dress code with seniority")
    print(entry, end="")

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry, encoding="utf-8")
    except OSError as error:
        print(f"Warning: could not save {output}: {error}", file=sys.stderr)


if __name__ == "__main__":
    main()
