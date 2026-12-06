"""Write one machine-written warning label to /output/entry.txt."""
import os


def main():
    # One sentence, 143 chars: concrete habit (password123, 11 accounts),
    # 3-beat escalation, punchline in the last words.
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry = "WARNING: The owner uses 'password123' on 11 accounts, so this device has locked itself, changed the password, and will not tell him what it is."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
