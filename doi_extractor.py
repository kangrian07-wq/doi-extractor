#!/usr/bin/env python3
"""Extract DOIs from messy text.

Reference lists, PDF text dumps, and emails hide DOIs inside punctuation
and URLs. This pulls them out, strips trailing sentence punctuation and
unbalanced brackets, and deduplicates while keeping first-seen order.
Standard library only.
"""
import argparse, re, sys

DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>]+", re.IGNORECASE)

def clean(doi):
    doi = doi.rstrip(".,;:!?")
    while doi.endswith(")") and doi.count("(") < doi.count(")"):
        doi = doi[:-1].rstrip(".,;:!?")
    while doi.endswith("]") and doi.count("[") < doi.count("]"):
        doi = doi[:-1].rstrip(".,;:!?")
    return doi

def extract(text):
    seen, out = set(), []
    for m in DOI_RE.finditer(text):
        doi = clean(m.group(0))
        key = doi.lower()
        if doi and key not in seen:
            seen.add(key); out.append(doi)
    return out

def main(argv=None):
    p = argparse.ArgumentParser(description="Extract DOIs from text.")
    p.add_argument("files", nargs="*", help="text files (default: stdin)")
    p.add_argument("--urls", action="store_true", help="print https://doi.org/ URLs")
    a = p.parse_args(argv)
    if a.files:
        text = "\n".join(open(f, encoding="utf-8", errors="replace").read() for f in a.files)
    else:
        text = sys.stdin.read()
    dois = extract(text)
    for doi in dois:
        print(f"https://doi.org/{doi}" if a.urls else doi)
    print(f"{len(dois)} unique DOI(s)", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
