# Quiz CLI

Single-module Python CLI that loads Aiken-format questions, shuffles them, quizzes the user with ANSI-colored feedback, and re-asks wrong answers.

## Commands

```sh
python3 learn.py learn.txt   # run the quiz
python3 -m pytest             # run tests (install pytest first if missing: pip install pytest)
```

## Repo conventions

- **Zero dependencies** outside Python stdlib (`from __future__ import annotations`, `dataclasses`, `pathlib`, `argparse`, `random`, `typing`).
- Use `python3` not `python`.
- No `pyproject.toml`, `setup.py`, or any build system.
- No linter/formatter/typechecker is configured or required.
- Docstrings and comments are in **German**.
- Aiken question format: prompt line, option lines (`A) ...`, `B) ...`, etc.), `ANSWER: X` line, blank line between questions.
- Tests live in `test_learn.py` at the repo root (no `tests/` directory). Uses `pytest` with `tmp_path` and `monkeypatch` fixtures.
- `.agents/skills/` has installed skills (`python-expert`, `python-testing-patterns`, `python-cli-prompt-generator`). Adhere to `python-expert/AGENTS.md` for Python code style.
- `PROMPT.md` is the original task specification, not agent instructions.

## File map

| File | Role |
|---|---|
| `learn.py` | CLI entrypoint and all logic |
| `test_learn.py` | Pytest tests |
| `learn.txt` | Sample question file |
| `PROMPT.md` | Original task spec (do not modify) |
| `README.md` | User docs |
| `LICENSE` | MIT |
