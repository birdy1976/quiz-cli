import io
import sys
import random
from pathlib import Path
from learn import load_questions, ask_question

# 1. Test das Parsen einer Aiken-Frage

def test_load_questions_single(tmp_path: Path) -> None:
    txt = """Frage 1?
A) Ja
B) Nein
C) Vielleicht
D) Wer weiss?
E) Hm?
ANSWER: A
"""
    f = tmp_path / "test.txt"
    f.write_text(txt)
    qs = load_questions(f)
    assert len(qs) == 1
    q = qs[0]
    assert q.prompt == "Frage 1?"
    assert q.answer == "A"
    assert len(q.options) == 5

# 2. Test dass ask_question korrekt Rückgabe und Ausgabe erzeugt

def test_ask_question(monkeypatch: any) -> None:
    q = type("Q", (), {
        "prompt": "Test?",
        "options": ["A) Ja", "B) Nein"],
        "answer": "A"
    })()
    rng = random.Random()
    # Simuliere Eingabe 'A'
    monkeypatch.setattr("builtins.input", lambda _: "A")
    captured = io.StringIO()
    monkeypatch.setattr(sys, "stdout", captured)
    result = ask_question(q, rng)
    out = captured.getvalue()
    assert result is True
    assert "Richtig!" in out
