# Godot-Experte · Godot Expert

[Deutsch](#deutsch) · [English](#english)

## Deutsch

Aktuelles Godot-4-Wissen für KIs, täglich aus den offiziellen Quellen
([godot](https://github.com/godotengine/godot),
[godot-docs](https://github.com/godotengine/godot-docs)) neu erzeugt, plus
Empfehlungen für fünf Geräteklassen: altes Handy, neues Handy, Einsteiger-PC,
Mittelklasse und High-End.

### Benutzen

**Jede KI mit Webzugriff** (nur wenn dieses Repo öffentlich ist):

> Lies https://raw.githubusercontent.com/cooexistenz/godot-experte/main/llms.txt
> und beantworte meine Godot-Frage damit.

**Claude Code** (Skill und MCP, funktioniert auch solange das Repo privat ist):

```sh
git clone https://github.com/cooexistenz/godot-experte ~/.claude/skills/godot-experte
claude mcp add --scope user godot-experte -- python3 ~/.claude/skills/godot-experte/mcp/server.py
```

Lokale Kopie aktualisieren: `git -C ~/.claude/skills/godot-experte pull`

**Andere MCP-Clients:** `python3 <pfad>/mcp/server.py` als stdio-Server eintragen.

### Aktuell halten

`.github/workflows/sync.yml` läuft täglich, holt neue Godot-Versionen und committet
nur echte Änderungen. Danach prüft `scripts/validate.py`, ob die Ratgeber noch zu
Godot passen. Schlägt das fehl, meldet GitHub den Lauf als rot.

Von Hand: `python3 scripts/sync.py && python3 scripts/validate.py`

### Was woher kommt

- `knowledge/`: automatisch aus den offiziellen Repos, nicht von Hand ändern.
- `guides/`, `godot/`: Empfehlungen dieses Projekts, keine offiziellen Godot-Werte.

Die Ratgeber und Wissensdateien sind auf Englisch geschrieben. Eine KI kann
trotzdem in deiner Sprache antworten.

### Lizenzen

Klassenreferenz: MIT (Godot Engine contributors). Seiten unter `knowledge/docs`:
CC BY 3.0 (Juan Linietsky, Ariel Manzur und die Godot-Community). Nicht mit der
Godot Foundation verbunden. Details in `NOTICE.md`.

---

## English

Up-to-date Godot 4 knowledge for AI assistants, rebuilt daily from the official
sources ([godot](https://github.com/godotengine/godot),
[godot-docs](https://github.com/godotengine/godot-docs)), plus recommendations for
five device tiers: old phone, new phone, entry-level PC, mid-range and high-end.

### Usage

**Any AI with web access** (only while this repository is public):

> Read https://raw.githubusercontent.com/cooexistenz/godot-experte/main/llms.txt
> and use it to answer my Godot question.

**Claude Code** (skill and MCP, also works while the repository is private):

```sh
git clone https://github.com/cooexistenz/godot-experte ~/.claude/skills/godot-experte
claude mcp add --scope user godot-experte -- python3 ~/.claude/skills/godot-experte/mcp/server.py
```

Update your local copy: `git -C ~/.claude/skills/godot-experte pull`

**Other MCP clients:** register `python3 <path>/mcp/server.py` as a stdio server.

### Staying current

`.github/workflows/sync.yml` runs daily, fetches new Godot releases and commits only
real changes. `scripts/validate.py` then checks that the guides still match Godot and
turns the run red if they do not.

By hand: `python3 scripts/sync.py && python3 scripts/validate.py`

### Where the content comes from

- `knowledge/`: generated from the official repositories, do not edit by hand.
- `guides/`, `godot/`: recommendations of this project, not official Godot values.

Guides and knowledge files are written in English. An AI can still answer in your
language.

### Licences

Class reference: MIT (Godot Engine contributors). Pages under `knowledge/docs`:
CC BY 3.0 (Juan Linietsky, Ariel Manzur and the Godot community). Not affiliated
with the Godot Foundation. Details in `NOTICE.md`.
