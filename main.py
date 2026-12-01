"""One word for Monday: still loading."""
import os, sys
ENTRY = "Buffering"
MAX_LEN = 20
MIN_LEN = 3
def stop(reason):
    print(f"rejected: {reason}", file=sys.stderr)
    raise SystemExit(1)
def check_single_word(line):
    if len(line.split()) != 1: stop("Monday gets exactly one word")
    if not line.isalpha(): stop("the one word must be letters only")
def check_limits(line):
    if not line.strip(): stop("entry is empty")
    if len(line) > MAX_LEN: stop(f"entry exceeds {MAX_LEN} characters")
    if len(line) < MIN_LEN: stop("the word is too short to name a day")
    if any(ord(ch) < 32 for ch in line): stop("control character found")
def check_finish(line):
    if "." in line: stop("a replacement name takes no period")
    if not line[0].isupper(): stop("the name starts with a capital")
    if line != line.strip(): stop("no padding around the word")
def check_entry(line):
    check_limits(line); check_single_word(line); check_finish(line)
def target_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")
def write_entry(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
def verify_entry(path):
    with open(path, "rb") as fh:
        if fh.read() != (ENTRY + "\n").encode("utf-8"):
            stop("output bytes mismatch")
def main():
    check_entry(ENTRY)
    path = target_path()
    write_entry(path)
    verify_entry(path)
if __name__ == "__main__":
    main()
