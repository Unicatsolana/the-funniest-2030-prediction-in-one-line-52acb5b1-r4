import os

# Picked over the earlier draft ("the one scheduled to discuss canceling
# meetings"): "Monday's" gives the loop a specific, believable target and
# cuts the setup, so the punch still lands on the last word.
ENTRY = "By 2030, our office AI will cancel half our meetings, starting with Monday's meeting about canceling meetings."

def validate_line(line):
    # Kit gate: /output/entry.txt is UTF-8, 1-160 characters, one line.
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line.strip():
        raise ValueError("entry must not be blank or padded")
    if "2030" not in line:
        raise ValueError("entry must be a prediction about 2030")
    line.encode("utf-8")
    return line

def write_entry(line):
    # Prefer the grader's /output; fall back to a local output/ directory
    # only when /output cannot be created or written.
    local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    candidates = ["/output", local_dir] if os.path.isdir("/output") or os.access("/", os.W_OK) else [local_dir]
    last_error = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "wb") as f:
                f.write(line.encode("utf-8"))
            # Read back byte-exact: the judged file must be the validated
            # line itself, with no trailing newline or encoding drift.
            with open(path, "rb") as f:
                if f.read() != line.encode("utf-8"):
                    raise ValueError(f"written entry does not match validated line: {path}")
            return path
        except OSError as exc:
            last_error = exc
    raise last_error

def main():
    validate_line(ENTRY)
    path = write_entry(ENTRY)
    print(path)
    print(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
