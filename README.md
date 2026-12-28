# Godot-Experte

Aktuelles Godot-4-Wissen für KIs, täglich aus den offiziellen Quellen
([godot](https://github.com/godotengine/godot),
[godot-docs](https://github.com/godotengine/godot-docs)) neu erzeugt, plus
Empfehlungen für fünf Geräteklassen.

## Benutzen

**Jede KI mit Webzugriff** (nur wenn dieses Repo öffentlich ist):

> Lies https://raw.githubusercontent.com/cooexistenz/godot-experte/main/llms.txt
> und beantworte meine Godot-Frage damit.

**Claude Code** (Skill und MCP, funktioniert auch solange das Repo privat ist):

```sh
git clone https://github.com/cooexistenz/godot-experte ~/.claude/skills/godot-experte
claude mcp add --scope user godot-experte -- python3 ~/.claude/skills/godot-experte/mcp/server.py
```

Zum Aktualisieren der lokalen Kopie: `git -C ~/.claude/skills/godot-experte pull`.

**Andere MCP-Clients:** `python3 <pfad>/mcp/server.py` als stdio-Server eintragen.

## Aktuell halten

`.github/workflows/sync.yml` läuft täglich, holt neue Godot-Versionen und committet
nur echte Änderungen. Danach prüft `scripts/validate.py`, ob die Ratgeber noch zu
Godot passen; schlägt das fehl, meldet GitHub den Lauf als rot.

Von Hand: `python3 scripts/sync.py && python3 scripts/validate.py`

## Was woher kommt

- `knowledge/`: automatisch aus den offiziellen Repos, nicht von Hand ändern.
- `guides/`, `godot/`: Empfehlungen dieses Projekts, keine offiziellen Godot-Werte.

## Lizenzen

Klassenreferenz: MIT (Godot Engine contributors). Seiten unter `knowledge/docs`:
CC BY 3.0 (Juan Linietsky, Ariel Manzur und die Godot-Community). Nicht mit der
Godot Foundation verbunden. Details in `NOTICE.md`.
