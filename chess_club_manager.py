"""Command-line entry point for the chess club manager.

Usage:
    python chess_club_manager.py <command> [args]

Commands:
    add-member <name> [rating]
    remove-member <name>
    set-rating <name> <rating>
    list-members [--active]
    record-attendance <date> <name> [name ...]
    record-dues <member> <amount> [paid_on]
    report
    export-csv [output.csv]
"""

from __future__ import annotations

import sys

from club import Club, ClubError


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__)
        return 1

    command, args = argv[0], argv[1:]
    club = Club()

    try:
        if command == "add-member":
            if not args:
                raise ClubError("usage: add-member <name> [rating]")
            name = args[0]
            rating = int(args[1]) if len(args) > 1 else None
            ok, message = club.add_member(name, rating)
            print(message)
            return 0 if ok else 1

        if command == "remove-member":
            if not args:
                raise ClubError("usage: remove-member <name>")
            ok, message = club.remove_member(args[0])
            print(message)
            return 0 if ok else 1

        if command == "set-rating":
            if len(args) < 2:
                raise ClubError("usage: set-rating <name> <rating>")
            ok, message = club.set_rating(args[0], int(args[1]))
            print(message)
            return 0 if ok else 1

        if command == "list-members":
            active_only = "--active" in args
            members = club.list_members(active_only=active_only)
            if not members:
                print("No members found.")
                return 0
            for member in members:
                rating = member.get("rating")
                rating_text = f" (rating {rating})" if rating is not None else ""
                active_text = "" if member.get("active", True) else "  [inactive]"
                print(f"- {member['name']}{rating_text}{active_text}")
            return 0

        if command == "record-attendance":
            if len(args) < 2:
                raise ClubError("usage: record-attendance <date> <name> [name ...]")
            ok, message = club.record_attendance(args[0], args[1:])
            print(message)
            return 0 if ok else 1

        if command == "record-dues":
            if len(args) < 2:
                raise ClubError("usage: record-dues <member> <amount> [paid_on]")
            ok, message = club.record_dues(args[0], float(args[1]), args[2] if len(args) > 2 else None)
            print(message)
            return 0 if ok else 1

        if command == "report":
            report = club.report()
            print(f"Members: {report['member_count']} (active {report['active_count']})")
            print(f"Meetings held: {report['meeting_count']}")
            print(f"Dues collected: ${report['dues_collected']:g}")
            for member in report["members"]:
                print(
                    f"  - {member['name']}: "
                    f"rating {member.get('rating') or 'n/a'}, "
                    f"meetings {member['meetings_attended']}, "
                    f"dues ${member['dues_paid']:g}"
                )
            return 0

        if command == "export-csv":
            output = args[0] if args else "members.csv"
            csv_text = club.export_csv()
            with open(output, "w", encoding="utf-8") as handle:
                handle.write(csv_text)
            print(f"Exported {len(club.list_members())} members to {output}")
            return 0

        print(f"Unknown command: {command}")
        print(__doc__)
        return 1
    except ClubError as exc:
        print(f"Error: {exc}")
        return 1
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
