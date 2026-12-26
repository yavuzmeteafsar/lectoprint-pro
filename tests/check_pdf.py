import re
import subprocess
import sys

ASCII_TR = ["Donusum", "donusum", "Adim", "adim", "icin", "cunku", "Sinav", "sinav", "Ozet", "ozet", "Tanim", "tanim", "Dogru", "Yanlis", "degil"]
EN_WORDS = ["the", "and", "which", "state", "states", "string", "answer", "true", "false", "subset", "closure"]
PLAIN = {"en": "In plain words", "hybrid": "Basit anlatım", "tr": "Basit anlatım"}
DRILLS = ["Check Yourself", "Kendini Test Et"]


def run(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout


def check(path, lang, plain=None):
    errors = []
    for line in run("pdffonts", path).splitlines()[2:]:
        cols = line.split()
        if "DejaVu" not in cols[0] and not cols[0].startswith("["):
            errors.append("non-DejaVu font: %s" % cols[0])
        if "no" in cols[-5:-3]:
            errors.append("font not embedded: %s" % cols[0])
    text = run("pdftotext", "-layout", path, "-")
    if not text.strip():
        errors.append("no text extracted")
    if lang in ("hybrid", "tr"):
        for w in ASCII_TR:
            if re.search(r"\b%s\b" % w, text):
                errors.append("ASCII-flattened Turkish word: %s" % w)
    if lang == "tr":
        body = re.sub(r"\([^)]*\)", " ", text)
        for w in EN_WORDS:
            if re.search(r"\b%s\b" % w, body, re.IGNORECASE):
                errors.append("English word outside parentheses in tr mode: %s" % w)
    for w in DRILLS:
        if w in text:
            errors.append("question drill block found (%s); Lectoprint Pro has none" % w)
    if plain is not None:
        n = len(re.findall(r"^\s*%s" % PLAIN[lang], text, re.M))
        if n != plain:
            errors.append("expected %d plain-words boxes, found %d" % (plain, n))
    pages = int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", path)).group(1))
    return pages, errors


if __name__ == "__main__":
    failed = False
    for arg in sys.argv[1:]:
        parts = arg.split(":")
        path, lang = parts[0], parts[1]
        pages, errors = check(path, lang, int(parts[2]) if len(parts) > 2 else None)
        print("%s [%s] %d pages: %s" % (path, lang, pages, "OK" if not errors else "FAIL"))
        for e in errors:
            print("   - " + e)
        failed |= bool(errors)
    sys.exit(1 if failed else 0)
