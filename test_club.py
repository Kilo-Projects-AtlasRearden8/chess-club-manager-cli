"""Offline tests for the chess club core logic (member logic focus)."""

from __future__ import annotations

import os
import tempfile
import unittest

from club import Club, ClubError


class TestClubMemberLogic(unittest.TestCase):
    def setUp(self) -> None:
        self.fd, self.path = tempfile.mkstemp(suffix=".json")
        os.close(self.fd)
        self.club = Club(data_file=self.path)

    def tearDown(self) -> None:
        os.unlink(self.path)

    def test_add_member(self):
        ok, message = self.club.add_member("Alice", 1200)
        self.assertTrue(ok)
        self.assertIn("Added member", message)
        members = self.club.list_members()
        self.assertEqual(len(members), 1)
        self.assertEqual(members[0]["name"], "Alice")
        self.assertEqual(members[0]["rating"], 1200)

    def test_add_member_duplicate(self):
        self.club.add_member("Bob")
        ok, message = self.club.add_member("Bob")
        self.assertFalse(ok)
        self.assertEqual(len(self.club.list_members()), 1)

    def test_add_member_empty_name(self):
        with self.assertRaises(ClubError):
            self.club.add_member("   ")

    def test_list_members_sorted(self):
        self.club.add_member("Charlie", 900)
        self.club.add_member("Alice", 1400)
        self.club.add_member("Bob", 1100)
        names = [m["name"] for m in self.club.list_members()]
        self.assertEqual(names, ["Alice", "Bob", "Charlie"])

    def test_set_rating(self):
        self.club.add_member("Dana")
        ok, message = self.club.set_rating("Dana", 1500)
        self.assertTrue(ok)
        self.assertEqual(self.club.list_members()[0]["rating"], 1500)

    def test_set_rating_unknown_member(self):
        ok, message = self.club.set_rating("Nobody", 1000)
        self.assertFalse(ok)

    def test_remove_member_marks_inactive(self):
        self.club.add_member("Eve")
        ok, message = self.club.remove_member("Eve")
        self.assertTrue(ok)
        all_members = self.club.list_members()
        active_members = self.club.list_members(active_only=True)
        self.assertEqual(len(all_members), 1)
        self.assertEqual(len(active_members), 0)
        self.assertFalse(all_members[0]["active"])

    def test_remove_member_unknown(self):
        ok, message = self.club.remove_member("Nobody")
        self.assertFalse(ok)

    def test_attendance_count(self):
        self.club.add_member("Frank")
        self.club.record_attendance("2026-01-05", ["Frank"])
        self.club.record_attendance("2026-01-12", ["Frank"])
        self.assertEqual(self.club.attendance_count("Frank"), 2)

    def test_dues_total(self):
        self.club.add_member("Grace")
        self.club.record_dues("Grace", 10)
        self.club.record_dues("Grace", 5)
        self.assertEqual(self.club.dues_total("Grace"), 15)

    def test_dues_negative_rejected(self):
        self.club.add_member("Heidi")
        with self.assertRaises(ClubError):
            self.club.record_dues("Heidi", -5)

    def test_report_structure(self):
        self.club.add_member("Ivan", 1300)
        self.club.record_attendance("2026-01-05", ["Ivan"])
        self.club.record_dues("Ivan", 20)
        report = self.club.report()
        self.assertEqual(report["member_count"], 1)
        self.assertEqual(report["meeting_count"], 1)
        self.assertEqual(report["dues_collected"], 20)
        member = report["members"][0]
        self.assertEqual(member["meetings_attended"], 1)
        self.assertEqual(member["dues_paid"], 20)

    def test_persistence_across_reload(self):
        self.club.add_member("Judy", 1100)
        reloaded = Club(data_file=self.path)
        self.assertEqual(len(reloaded.list_members()), 1)
        self.assertEqual(reloaded.list_members()[0]["rating"], 1100)


if __name__ == "__main__":
    unittest.main()
