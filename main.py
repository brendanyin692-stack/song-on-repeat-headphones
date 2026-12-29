from pathlib import Path

entry = (
    "My longest-looped song is a 2-minute 80s-style training montage "
    "I've played 800 times, mostly while lying face-down on the rug avoiding taxes."
)

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(entry + "\n", encoding="ascii")
print(entry)
