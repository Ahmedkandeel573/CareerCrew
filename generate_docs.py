import os

ROOT = "."
OUTPUT = "PROJECT_FULL_DOCUMENTATION.txt"

IGNORE = {
    ".git", ".venv", "venv", "env", "node_modules",
    "__pycache__", ".idea", ".vscode", "dist", "build",
    ".next", "coverage", ".pytest_cache"
}

IGNORE_EXTENSIONS = {
    ".pyc", ".pyo", ".exe", ".dll", ".so",
    ".jpg", ".jpeg", ".png", ".gif", ".webp",
    ".mp4", ".mp3", ".pdf", ".zip", ".rar",
    ".db", ".sqlite", ".bin", ".pt", ".pth",
    ".keras", ".h5", ".onnx"
}

with open(OUTPUT, "w", encoding="utf-8") as out:

    out.write("=" * 80 + "\n")
    out.write("PROJECT ARCHITECTURE & FULL SOURCE CODE\n")
    out.write("=" * 80 + "\n\n")

    out.write("PROJECT STRUCTURE\n\n")

    for current, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE)
        files = sorted(files)

        level = current.replace(ROOT, "").count(os.sep)
        indent = "    " * level

        folder = os.path.basename(current) or "PROJECT"
        out.write(f"{indent}{folder}/\n")

        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext not in IGNORE_EXTENSIONS:
                out.write(f"{indent}    {file}\n")

    out.write("\n\n")
    out.write("=" * 80 + "\n")
    out.write("FILES CONTENT\n")
    out.write("=" * 80 + "\n\n")

    for current, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE)

        for file in sorted(files):
            path = os.path.join(current, file)
            ext = os.path.splitext(file)[1].lower()

            if ext in IGNORE_EXTENSIONS:
                continue

            out.write("\n" + "=" * 80 + "\n")
            out.write(f"FILE: {path}\n")
            out.write("=" * 80 + "\n\n")

            try:
                if os.path.getsize(path) > 500_000:
                    out.write("[Skipped: File larger than 500 KB]\n")
                    continue

                with open(path, "r", encoding="utf-8") as f:
                    out.write(f.read())

            except (UnicodeDecodeError, PermissionError, OSError):
                out.write("[Skipped: Binary or unreadable file]\n")

            out.write("\n\n")

print(f"Documentation generated: {OUTPUT}")
