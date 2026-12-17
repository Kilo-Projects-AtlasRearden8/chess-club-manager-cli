"""Core logic for the chess club manager CLI.

Local-first: everything is stored in a single JSON file owned by the
organizer. No accounts, no internet, no API keys.
"""

from __future__ import annotations

import csv
import io
import json
import os
from datetime import date
from typing import Any


DEFAULT_DATA_FILE = "club.json"


class ClubError(Exception):
    """Raised when a club operation cannot be completed."""


class Club:
    """A chess club with members, meeting attendance, and dues records."""

    def __init__(self, data_file: str = DEFAULT_DATA_FILE) -> None:
        self.data_file = data_file
        self.members: dict[str, dict[str, Any]] = {}
        self.attendance: list[dict[str, Any]] = []
        self.dues: list[dict[str, Any]] = []
        self._loaded = False
        self.load()

    def load(self) -> None:
        """Load club state from the JSON data file, if it exists."""
        self.members = {}
        self.attendance = []
        self.dues = []
        if not os.path.exists(self.data_file):
            self._loaded = True
            return
        with open(self.data_file, "r", encoding="utf-8") as handle:
            content = handle.read().strip()
        if not content:
            self._loaded = True
            return
        data = json.load(io.StringIO(content))
        self.members = {
            str(name): dict(info) for name, info in data.get("members", {}).items()
        }
        self.attendance = list(data.get("attendance", []))
        self.dues = list(data.get("dues", []))
        self._loaded = True

    def save(self) -> None:
        """Persist club state to the JSON data file."""
        data = {
            "members": self.members,
            "attendance": self.attendance,
            "dues": self.dues,
        }
        with open(self.data_file, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)

    def add_member(self, name: str, rating: int | None = None) -> tuple[bool, str]:
        """Add a member. Returns (ok, message)."""
        name = name.strip()
        if not name:
            raise ClubError("member name cannot be empty")
        if name in self.members:
            return False, f"Member '{name}' already exists"
        self.members[name] = {
            "name": name,
            "rating": rating,
            "joined": date.today().isoformat(),
            "active": True,
        }
        self.save()
        return True, f"Added member '{name}'"

    def remove_member(self, name: str) -> tuple[bool, str]:
        """Mark a member inactive (records are kept for history)."""
        if name not in self.members:
            return False, f"Member '{name}' not found"
        self.members[name]["active"] = False
        self.save()
        return True, f"Marked member '{name}' inactive"

    def set_rating(self, name: str, rating: int) -> tuple[bool, str]:
        """Update a member's chess rating."""
        if name not in self.members:
            return False, f"Member '{name}' not found"
        self.members[name]["rating"] = rating
        self.save()
        return True, f"Updated rating for '{name}' to {rating}"

    def list_members(self, active_only: bool = False) -> list[dict[str, Any]]:
        """Return members sorted by name."""
        members = list(self.members.values())
        if active_only:
            members = [m for m in members if m.get("active", True)]
        return sorted(members, key=lambda m: m["name"])

    def record_attendance(
        self, meeting_date: str, names: list[str]
    ) -> tuple[bool, str]:
        """Record attendance for one meeting date."""
        if not names:
            raise ClubError("at least one member name is required")
        missing = [n for n in names if n not in self.members]
        if missing:
            raise ClubError("unknown members: " + ", ".join(missing))
        self.attendance.append(
            {"date": meeting_date, "members": list(names)}
        )
        self.save()
        return (
            True,
            f"Recorded attendance for {meeting_date}: {', '.join(names)}",
        )

    def attendance_count(self, name: str) -> int:
        """Number of meetings a member has attended."""
        return sum(1 for meeting in self.attendance if name in meeting["members"])

    def record_dues(
        self, member: str, amount: float, paid_on: str | None = None
    ) -> tuple[bool, str]:
        """Record a dues payment for a member."""
        if member not in self.members:
            return False, f"Member '{member}' not found"
        if amount < 0:
            raise ClubError("dues amount cannot be negative")
        self.dues.append(
            {
                "member": member,
                "amount": float(amount),
                "date": paid_on or date.today().isoformat(),
            }
        )
        self.save()
        return True, f"Recorded ${amount:g} dues payment from '{member}'"

    def dues_total(self, member: str) -> float:
        """Total dues paid by a member."""
        return sum(
            entry["amount"] for entry in self.dues if entry["member"] == member
        )

    def report(self) -> dict[str, Any]:
        """Summary report of the club."""
        members = self.list_members()
        return {
            "member_count": len(members),
            "active_count": sum(1 for m in members if m.get("active", True)),
            "meeting_count": len(self.attendance),
            "dues_collected": round(
                sum(entry["amount"] for entry in self.dues), 2
            ),
            "members": [
                {
                    "name": m["name"],
                    "rating": m.get("rating"),
                    "active": m.get("active", True),
                    "meetings_attended": self.attendance_count(m["name"]),
                    "dues_paid": round(self.dues_total(m["name"]), 2),
                }
                for m in members
            ],
        }

    def export_csv(self) -> str:
        """Export the member report as CSV text."""
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(
            [
                "name",
                "rating",
                "joined",
                "active",
                "meetings_attended",
                "dues_paid",
            ]
        )
        for member in self.list_members():
            writer.writerow(
                [
                    member["name"],
                    member.get("rating") or "",
                    member.get("joined", ""),
                    member.get("active", True),
                    self.attendance_count(member["name"]),
                    f"{self.dues_total(member['name']):g}",
                ]
            )
        return buffer.getvalue()
