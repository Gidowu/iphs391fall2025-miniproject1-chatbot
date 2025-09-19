# format_logs.py
import json, sys, glob, os
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("logs")
OUT_DIR = Path("transcripts")
OUT_DIR.mkdir(exist_ok=True)

def pick_input(path_arg: str | None) -> Path:
    if path_arg:
        p = Path(path_arg)
        if not p.exists():
            sys.exit(f"[!] Not found: {p}")
        return p
    # auto-pick latest session_*.jsonl
    files = sorted(LOG_DIR.glob("session_*.jsonl"))
    if not files:
        sys.exit("[!] No logs found in ./logs. Run `python app.py` first.")
    return files[-1]

def load_jsonl(path: Path):
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                # skip malformed lines gracefully
                continue

def format_turn(ts: float, user: str | None, atlas: str | None, i: int):
    when = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
    parts = [f"--- Turn {i} ({when}) ---"]
    if user is not None:
        parts.append(f"You: {user}".rstrip())
    if atlas is not None:
        parts.append(f"Atlas: {atlas}".rstrip())
    return "\n".join(parts)

def main():
    in_path = pick_input(sys.argv[1] if len(sys.argv) > 1 else None)
    turns = list(load_jsonl(in_path))
    if not turns:
        sys.exit(f"[!] Empty log: {in_path}")

    # produce clean text transcript
    lines = []
    for i, t in enumerate(turns, 1):
        ts = t.get("t", 0.0)
        user = t.get("user")
        atlas = t.get("atlas") or t.get("assistant")
        lines.append(format_turn(ts, user, atlas, i))
    transcript = "\n\n".join(lines) + "\n"

    # write to transcripts/ matching filename
    out_path = OUT_DIR / (in_path.stem + ".txt")
    out_path.write_text(transcript, encoding="utf-8")

    # also print to stdout so you can copy-paste
    print(f"[✓] Wrote {out_path}")
    print("\n" + transcript)

if __name__ == "__main__":
    main()
