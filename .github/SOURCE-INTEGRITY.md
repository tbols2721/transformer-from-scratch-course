# Offline integrity gate
The workflow checks tracked UTF-8 first-party text selected by explicit paths:
- `AGENTS.md`
- `.github/`
- `lessons/`
- `reference/python/`
- `reference/Graphing_Workshop.ipynb`
- `workbook.ipynb`
- `README.md`
- `PIPELINE.md`
- `LEARNING.md`
- `MAP.md`
- `NOTATION.md`
- `PRACTICE.md`
- `SOURCES.md`
It parses Python AST, JSON/notebook structure, TOML and shell syntax; recognizes
a limited set of high-confidence credential formats with values withheld.
It validates material manifest paths and metadata shape when applicable.
It does not execute or import examples, run GPU/model training, access cloud
services, download dependencies, validate YAML semantics, or scan complete
commit history. It does not inspect binary PDFs or third-party shelves and is
not a complete secret scanner or vulnerability assessment. For binary updates,
review source attribution and recorded hashes separately before publication.
Historical material, permissions and licensing are unchanged.
