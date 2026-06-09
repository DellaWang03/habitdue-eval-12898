# HabitBoard

HabitBoard is a small Flask dashboard for tracking recurring habits across a team.
It ships with in-memory sample data so the app can be run without a database.

## Local Setup

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e ".[test]"
flask --app habitboard.app run
```

Run tests:

```bash
pytest
```

## Current Behavior

The `/habits` page supports search, status, tag and pagination controls. Some of
the filtering and pagination behavior still needs refinement.
