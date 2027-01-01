# Transformer from scratch

- Keep the learning method in `LEARNING.md`: predictable concrete examples, then notation, loops and separate worked examples. Preserve the blank learner workbook and avoid tracking learner work.
- Use synthetic examples. Do not commit personal data, tutoring logs, credentials, machine paths, model weights or notebook execution outputs.
- Routine checks must not execute notebook cells, model training, GPU workloads, downloads or API calls. Keep math reference sources and original source notices intact; do not add a new license or republish third-party material without permission.
- Keep lessons, notation, maps, reference links and workbook structure consistent when changing examples; distinguish historical results from tests actually run.
- Before a commit, run `python3 .github/check_source.py` from the root. It checks scoped text, Python AST, notebook/JSON structure and selected credential signatures. It does not prove mathematical correctness, test training, process PDFs or provide exhaustive security scanning. See `.github/SOURCE-INTEGRITY.md`.
