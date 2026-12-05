import os

ENTRY_LINE = "I pinned my budget sheet to the top; the app moved it under 'Recently ignored' and labeled the demotion 'smart sorting'."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    if not ENTRY_LINE.strip() or not 1 <= len(ENTRY_LINE) <= 140:
        raise ValueError("entry line fails the 1-140 character gate")
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
