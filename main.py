import os
from pathlib import Path

TEXT = 'Communication: you tell me your problems nightly but ignored my drooping for 8 days, then flooded me twice in 1 hour. Verdict: great listener, unreliable manager.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
