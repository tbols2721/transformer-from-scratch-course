# Pipeline, architecture and maintenance guide

## Scope and architecture

Transformer from Scratch course. A nine-stop learning path that builds weighted sums, score tables, stable softmax, attention, embeddings and positions, decoder blocks, loss, gradient checks and a deliberately small training experiment. `lessons/` contains the guided exercises; [LEARNING.md](LEARNING.md), [MAP.md](MAP.md), [NOTATION.md](NOTATION.md), [PRACTICE.md](PRACTICE.md) define the study sequence and task boundaries. [reference/python/README.md](reference/python/README.md) is the standalone math companion; `reference/python/worked/`, `study.py` and `plotbook.py` provide original executable examples. `workbook.ipynb` stays blank, and `reference/Graphing_Workshop.ipynb` contains worked drawings. Neither notebook runs in CI.

This page records the committed workflow, source checks and branch policy, not a guarantee that all teaching materials, dependencies, hardware or external services have been tested. Read [README.md](README.md) and [AGENTS.md](AGENTS.md) before changes. Configuration reviewed 2027-01-01 at [d9e71c81e010](https://github.com/tbols2721/transformer-from-scratch-course/tree/d9e71c81e0103ebe0d059afbbda11e1eaee0941b).

## CI workflow and scope

[Offline source integrity](.github/workflows/source-integrity.yml) triggers on pull requests, pushes to main, and manual dispatch. One job `static` on Ubuntu 24.04, timeout 10 minutes, checks out the reviewed snapshot through a SHA-pinned Actions checkout with `persist-credentials: false`, then runs `python3 .github/check_source.py`. Workflow permissions are `contents: read`. There is no build, test-execution, release, signing, deployment or publication job. Manual dispatch only repeats the static checker.

[Source integrity scope](.github/SOURCE-INTEGRITY.md): `AGENTS.md`, `.github/`, `lessons/`, `reference/python/`, `reference/Graphing_Workshop.ipynb`, `workbook.ipynb`, `README.md`, `LEARNING.md`, `MAP.md`, `NOTATION.md`, `PRACTICE.md`, `SOURCES.md`, and `PIPELINE.md`. The companion ZIP, PDFs and binary artifacts are outside the text check.

## Local checks and dependencies

Use Python 3.11+ (standard library including tomllib), Git and Bash in an isolated source checkout. The check is a safe static entry point, without model/runtime imports or training.

```sh
python3 .github/check_source.py
git diff --check
```

Run the static checker at the root. For an individually approved learning session the README gives `cd reference/python` and `python study.py 44 2 --predict`, then the separate `--steps` / `--plot` example. Those are learning actions, not the CI gate. Scientific plotting dependencies and notebook execution are separate and must use synthetic data.

## Security, provenance and known limitations

The checker enumerates tracked paths, rejects unsafe/symlink paths within the configured text scope, reads UTF-8 text and fails on selected high-confidence credential signatures (credential type and filename only, value withheld). Its self-test uses synthetic signatures. It parses Python AST, JSON/notebook structure, TOML and shell syntax, but does not execute course or model code, validate YAML semantics or check every possible security issue. It does not scan history, ignored files, all possible credential formats or binary inputs. No dedicated Gitleaks, CodeQL, dependency/advisory or runner OS vulnerability scan is configured. Do not call a green static result a complete security audit.

The checker verifies notebook JSON has a cells list, not that the cells are correct or that outputs reproduce. It does not check the complete mathematics, grade learner answers, run Python examples, compare the companion ZIP with source, or prove the training loop works. Keep the workbook blank; study progress and attempts stay in ignored `work/` and `*.local.ipynb`. Do not generate or publish a personal workbook during CI.

No custom secret name is referenced by the workflow. Only GitHub's implicit short-lived checkout token is used under contents-read permissions with no retention; do not print it or add broad credentials. No cloud API key, model provider key, learner data, credentials, private paths or real outputs belong in source or test logs. If a credential is confirmed exposed, revoke or rotate it and separately review history. Preserve source notices and original license terms; do not infer redistribution permission from an existing URL, hash or public repository.

## Protected branch and release policy

Main has active default-branch deletion/non-fast-forward protections. The Verified merge checks ruleset requires normal pull requests, resolved review threads, and successful up-to-date `static` check; the approval count is zero but independent review remains normal project practice. There are no bypass actors. Version-tag patterns `v*`, `rust-v*` and numeric-leading tags cannot be updated/deleted. No version or release is created for a documentation change.

A main merge publishes the public source and existing companion material, not a course build or a generated PDF release. Changes to the math companion ZIP must be independently regenerated and reviewed, with appropriate provenance and actual tests. This docs-only update does not alter lessons, notebooks, examples, the ZIP or license notices. Use [SOURCES.md](SOURCES.md) for attribution; cite original sources without reconstructing third-party content.

## Failure handling

Inspect the exact failing job and its candidate SHA. Fix the underlying invalid path, parsing error, manifest inconsistency or confirmed credential problem; never add an ignore pattern to conceal an actual finding. If a legitimate new document is added, extend only the exact intended scope entry, not the broad scope or credential rules. Revalidate before normal PR merge and verify main checks separately. Revert through a reviewed PR instead of rewriting history. Keep previous known-good source, current local data, rights metadata and learner state intact. Document what was actually checked and what was outside scope.
