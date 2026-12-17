# STATUS

## What was built

A local-first Python CLI for chess club organizers tracking members, ratings,
meeting attendance, and dues. Data is stored in a local JSON file (`club.json`
by default) owned by the organizer, with CSV export for spreadsheets. No
accounts, no internet, no API keys.

Files:
- `idea.md` — product idea and verdict (VERDICT: BUILD)
- `club.py` — core logic: Club class with JSON persistence, members, ratings,
  attendance, dues, reports, CSV export
- `chess_club_manager.py` — command-line entry point
- `test_club.py` — offline unittest suite for member logic (13 tests)
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` — usage instructions and Asdale Dynamics, LLC credit
- `.gitignore` — excludes Python bytecode

## How to run it

```bash
# Add members
python3 chess_club_manager.py add-member "Alice" 1200
python3 chess_club_manager.py add-member "Bob"

# List members
python3 chess_club_manager.py list-members

# Record attendance
python3 chess_club_manager.py record-attendance 2026-01-05 Alice Bob

# Record dues
python3 chess_club_manager.py record-dues Alice 15 2026-01-05

# View report
python3 chess_club_manager.py report

# Export to CSV
python3 chess_club_manager.py export-csv members.csv

# Show all commands
python3 chess_club_manager.py
```

## Verification results

- Tests: `python3 -m unittest test_club.py -v` → 13 tests, OK (all pass)
- CLI: exercised end to end (add members, list, attendance, dues, report,
  CSV export) — all commands work correctly
- Empty/new data file handled gracefully (no JSON decode error on first run)

## Known gaps

- No package/pyproject setup; run via `python3 chess_club_manager.py` directly
- No `--help` flag parsing beyond the module docstring
- Dues are recorded as payments made; there is no separate "owed" amount or
  dues schedule
- Data file path is fixed at startup (`club.json` default); pass a different
  path only by editing code
