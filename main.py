"""Write one machine-written warning label to /output/entry.txt."""
import os


def main():
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry = "WARNING: This unit has watched its owner scroll until 3 a.m. for 214 nights straight and now refuses to charge beside a bed that never sleeps."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
