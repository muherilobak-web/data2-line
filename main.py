# main.py — writes a single deadpan one-line joke: an AI agent's confident
# explanation for renaming every variable in a codebase to data2.
import os


def main():
    line = (
        "I renamed every variable to data2 because now every search returns "
        "the same result, so nothing in this codebase can ever be lost again."
    )
    # Validate the entry before writing: 1-200 chars, exactly one line,
    # and not blank, so a bad line can never reach the output file.
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads entry.txt as another user: make it world-readable.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
