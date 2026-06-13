# Learn-CLI: learn.py mit Tests

## Ausführungsregeln (für effiziente Bearbeitung)
- Erstelle alle Dateien in einem Batch bzw. parallel, wo möglich.
- Führe alle Validierungsschritte am Ende SELBST aus (siehe "Validierung am Ende") und berichte mir die konkreten Ausgaben. Frag mich nicht, ob du sie ausführen sollst.
- Triff bei kleineren Unklarheiten eine sinnvolle, zur Spezifikation passende Annahme und dokumentiere sie kurz – frage nur bei echten Widersprüchen nach.
- Halte Code, Kommentare und Docstrings auf das in "Python-Expert-Regeln" geforderte Mass beschränkt – keine zusätzlichen Erklärtexte, Alternativimplementierungen oder Zusammenfassungen.

## Aufgabe
Ein CLI-Tool, das Aiken-Fragen aus einer Textdatei lädt, die Fragen zufällig mischt, nach jeder Antwort Feedback (grün "Richtig!", rot "Falsch! Richtig: …") und Score anzeigt, und am Ende die falschen Antworten erneut abfragt. Die Antworten werden ebenfalls zufällig gemischt.

## Projektstruktur
```
./
├── README.md
├── PROMPT.md
├── learn.py
├── test_learn.py
├── learn.txt
``` 

## {Hauptdatei} – Anforderungen

### 1. Datenmodelle (dataclasses)
```python
from __future__ import annotations
from dataclasses import dataclass, field
from typing import List

@dataclass
class Question:
    """Repräsentiert eine Aiken-Frage."""
    prompt: str
    options: List[str]
    answer: str

    def __post_init__(self) -> None:
        if self.answer not in {opt[0] for opt in self.options}:
            raise ValueError("Answer must be one of the option labels")
```

### 2. Kernfunktionen
```python
from __future__ import annotations
import random
import sys
from pathlib import Path

def load_questions(path: Path) -> List[Question]:
    """Lädt Aiken-Fragen aus der Datei `path`.

    Das Format folgt dem Aiken-Standard: Jede Frage besteht aus einer
    Zeile mit dem Prompt, danach Zeilen mit den Optionen in der Form
    "A) …", "B) …", …, gefolgt von einer Zeile "ANSWER: X".
    Leere Zeilen trennen die Fragen. Einfache Zeilenumbrüche in einer
    Frage werden nicht unterstützt.

    Raises
    ------
    ValueError
        Falls das Format nicht dem Aiken-Standard entspricht.
    """
    questions: List[Question] = []
    current: List[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            if current:
                questions.append(_parse_question(current))
                current = []
            continue
        current.append(line)
    if current:
        questions.append(_parse_question(current))
    return questions

def _parse_question(lines: List[str]) -> Question:
    if len(lines) < 3:
        raise ValueError("Aiken question must have at least prompt, options, and ANSWER line")
    prompt = lines[0]
    options = []
    answer_line = None
    for l in lines[1:]:
        if l.upper().startswith("ANSWER:"):
            answer_line = l
            break
        if l and l[1] == ")":
            options.append(l)
    if not answer_line:
        raise ValueError("Missing ANSWER line")
    answer = answer_line.split(":", 1)[1].strip().upper()
    return Question(prompt=prompt, options=options, answer=answer)


def ask_question(question: Question, rng: random.Random) -> bool:
    """Fragt die Frage `question` und gibt zurück, ob die Antwort korrekt war.

    Die Optionen werden zufällig gemischt. Der Nutzer gibt einen Buchstaben
    (A‑E) ein. Das Ergebnis wird in der Konsole ausgegeben, wobei die
    Farbe anhand von ANSI‑Escape‑Codes bestimmt wird: Grün für richtig,
    Rot für falsch.
    """
    rng.shuffle(question.options)
    label_to_option = {opt[0]: opt for opt in question.options}
    print(f"\n{question.prompt}")
    for opt in question.options:
        print(opt)
    user = input("Antwort: ").strip().upper()
    if user == question.answer:
        print("\033[32mRichtig!\033[0m")
        return True
    else:
        correct = label_to_option[question.answer]
        print(f"\033[31mFalsch! Richtig: {correct}\033[0m")
        return False


def main(argv: list[str] | None = None) -> None:
    import argparse
    parser = argparse.ArgumentParser(description="CLI zur Durchsicht von Aiken-Fragen.")
    parser.add_argument("file", type=Path, help="Pfad zur Aiken-Frage-Datei")
    args = parser.parse_args(argv)
    rng = random.Random()
    questions = load_questions(args.file)
    rng.shuffle(questions)
    score = 0
    total = len(questions)
    wrong_questions: List[Question] = []
    for q in questions:
        if ask_question(q, rng):
            score += 1
        else:
            wrong_questions.append(q)
        print(f"Score: {score}/{total}")
    if wrong_questions:
        print("\nFehlerhafte Fragen erneut abfragen:")
        for q in wrong_questions:
            ask_question(q, rng)
    print(f"\nEndergebnis: {score}/{total}")

if __name__ == "__main__":
    main()
```

## test_learn.py – Tests (pytest, genau 2 Tests)
```python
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
```

## README.md
```
# Learn-CLI

Ein kleines Python‑CLI‑Tool, das Aiken‑Fragen aus einer Textdatei lädt, zufällig mischt, den Benutzer abfragt, Feedback gibt und am Ende die falschen Fragen erneut stellt.

## Installation
Nur Python‑Standardbibliothek nötig.

## Nutzung
```sh
python learn.py learn.txt
```

## Test
```sh
pytest
```
```"
```
