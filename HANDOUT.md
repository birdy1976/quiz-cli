# Mein Vorgehen

## Setup
* Notebook mit Ubuntu 24.04 und Zed
* Mac Mini M2 Pro (32 GB RAM) mit Ollama

## Repository einrichten
Auf GitHub neues Repository anlegen mit:
* Add README
* Add .gitignore (Python)
* Add license (MIT)

## Tunnel zu Ollama auf Mac
Auf Notebook (Befehl erklären):

`ssh -t me@mac.local -L 11434:localhost:11434 -- /opt/homebrew/bin/tmux`

Ollama uf Mac starten:

`OLLAMA_MAX_LOADED_MODELS="1"
  OLLAMA_KEEP_ALIVE="-1"
  OLLAMA_FLASH_ATTENTION="1"
  OLLAMA_KV_CACHE_TYPE="q8_0"
  /opt/homebrew/opt/ollama/bin/ollama serve`

## Projekt einrichten

Repository klonen:

`git clone https://github.com/birdy1976/quiz-cli.git`

Zed öffnen …

`zed quiz-cli/`

… und prüfen, ob Ollama als Provider erkannt wird und `qwen3.6:35b-a3b` laden.

Skills installieren:

`npx skills add https://github.com/birdy1976/skills --skill python-cli-prompt-generator`

`npx skills add https://github.com/shubhamsaboo/awesome-llm-apps --skill python-expert`

`npx skills add https://github.com/wshobson/agents --skill python-testing-patterns`

**Skills:** Auf https://www.skills.sh/ gibt es ein Skill-Verzeichnis.

**Hinweis:** Der `python-cli-prompt-generator` ist selbst erstellt o_O

Sicherstellen, dass Pytest installiert ist:

`pipx install pytest`

## Auftrag (Prompt) erstellen
Dem Zed Agent (im Write-Profil) den Auftrag generieren lassen:

```
Erstelle die Datei @PROMPT.md mit /python-cli-prompt-generator pytest-mini:

A) learn.py mit Python 3:
* Nimmt als Argument eine Textdatei mit Aiken-Fragen
* Nach jeder Frage: Feedback (richtig/falsch) und Score zeigen
* In Grün: "Richtig!" In Bold: "Falsch! Richtig: {richtige Antwort}"
* Am Schluss werden die falschen Antworten noch einmal abgefragt
* Mische beim Lernen die Reihenfolge der Fragen und Antworten

B) Die Textdatei „learn.txt” mit Testfragen
* Thema: Allgemeinwissen; Format: Aiken-Fragen
* Sieben Fragen mit je fünf Antworten (A bis E)
* Die Antworten sind ähnlich lang und plausibel

Beispiel einer Aiken-Frage:

Ist das eine Frage?
A) Ja
B) Nein
C) Vielleicht
D) Wer weiss?
E) Hm?
ANSWER: A
```

## Zed Agent beauftragen
```
Du bist ein /python-expert führe @PROMPT.md aus! Bei Fragen melden. Danke!
```

Ab und zu schauen, was läuft; evtl. helfen oder unterbrechen.

## Programm testen
Programm testen und Probleme / Änderungen an Zed Agenten melden.

## AGENT.md
Die Datei `AGENT.md` erstellen in OpenCode (hat Skill dafür):

`/init`

`AGENT.md` hilft Agenten bei der Einarbeit in das Projekt.

## Erster Release
Sobald das Programm sauber läuft, erstes Mal commiten:

`git status`

`git add *`

`git commit -m "v1.0.0: Initial release"`

**Tipp:** Auf GitHub taggen, damit es leicht ist für Nutzer:innen.

## Features ergänzen

Den Agenten (Ask/Plan-Profil) ein weiteres Feature planen lassen ツ
