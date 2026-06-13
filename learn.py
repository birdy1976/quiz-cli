from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import argparse
import random
import sys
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
