import os

# One line for a stranger, written exactly as it should read. No trailing newline.
# The line is a single sentence; the program writes it byte-for-byte to entry.txt.
LINE = "This is your official notice: somewhere, a stranger's whole day got better just because you smiled at them once — and today, that stranger is you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
