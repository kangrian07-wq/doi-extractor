# doi-extractor

Extract DOIs from messy text — reference lists, PDF text dumps, emails.
Trailing sentence punctuation and unbalanced brackets are stripped,
duplicates removed, first-seen order kept. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/doi-extractor
cd doi-extractor
python3 doi_extractor.py examples/references.txt
python3 doi_extractor.py --urls references.txt   # full doi.org links
cat paper.txt | python3 doi_extractor.py
```

## Tests

```bash
python3 -m unittest -v
```
