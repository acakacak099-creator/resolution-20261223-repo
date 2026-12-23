import os

LINE = (
    "Resolution: no phone in bed. Broke it at 11:58 p.m. — I had to Google "
    "whether resolutions start at 12:00 or if I had two free minutes left."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
