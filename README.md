# Chess Club Manager CLI

A local-first Python CLI for chess club organizers who track members, ratings,
meeting attendance, and dues. Everything is stored in a JSON file you own — no
accounts, no internet, no API keys.

Built by Asdale Dynamics, LLC — beginner-friendly tools published plain English,
step by step, never condescending.

## Why this exists

Today many small chess clubs run on paper sign-up sheets and group chats.
Rosters go stale, attendance counts are disputed, and dues collection is manual
and error-prone. This tool keeps member, rating, attendance, and dues records in
one local JSON file and exports CSV for spreadsheets.

## Usage

Create a club data file and add members:

```bash
python chess_club_manager.py add-member "Alice" 1200
python chess_club_manager.py add-member "Bob" 1100
python chess_club_manager.py add-member "Charlie"
```

List members:

```bash
python chess_club_manager.py list-members
```

Record attendance for a meeting:

```bash
python chess_club_manager.py record-attendance 2026-01-05 Alice Bob
```

Record a dues payment:

```bash
python chess_club_manager.py record-dues Alice 15 2026-01-05
```

View the club report:

```bash
python chess_club_manager.py report
```

Export members to CSV:

```bash
python chess_club_manager.py export-csv members.csv
```

See all commands:

```bash
python chess_club_manager.py
```

## Commands

| Command | Purpose |
|---------|---------|
| `add-member <name> [rating]` | Add a member with an optional rating |
| `remove-member <name>` | Mark a member inactive |
| `set-rating <name> <rating>` | Update a member's rating |
| `list-members [--active]` | List members (optionally active only) |
| `record-attendance <date> <name> [name ...]` | Record who attended a meeting |
| `record-dues <member> <amount> [paid_on]` | Record a dues payment |
| `report` | Show club summary |
| `export-csv [output.csv]` | Export members to CSV |

## Local-first, no keys

Data lives in `club.json` in the folder where you run the tool. No network
calls, no login, no secrets. Move the JSON file to back it up or share it.

## Tests

Run the offline test suite:

```bash
python -m unittest test_club.py -v
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Credit: Asdale Dynamics, LLC
