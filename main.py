import os
from pathlib import Path

TEXT = "Strength: you relocated me 6 times chasing 'better light,' including 11 days facing a wall. Development area: the window was 2 feet away the entire quarter."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
