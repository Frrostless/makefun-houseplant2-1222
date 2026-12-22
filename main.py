import os
from pathlib import Path

TEXT = 'Meets expectations: you watered me 4 times in 90 days, then apologized to my one surviving leaf like it was the whole team. Rating: 2/5 — promotion to the sunny sill denied.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
