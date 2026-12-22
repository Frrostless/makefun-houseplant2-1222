import os
from pathlib import Path

TEXT = "Attendance: you left for 19 days, told your neighbor 'just mist it,' and returned calling my 3 yellow leaves a growth opportunity. Final rating: needs supervision."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
