Problem: Chess club organizers track members, ratings, meeting attendance, and dues on paper sign-up sheets and group chats, so rosters go stale, attendance counts are disputed, and dues collection is manual and error-prone. Example: the Riverside Chess Club treasurer learns a member missed three meetings and owes $15 in dues only after the paper sign-up sheet is misplaced at the fourth meeting.
Who: Volunteer organizers of small community chess clubs (5–60 members) who run weekly meetings and collect dues.
Today: They use paper sign-up sheets and group chats, which hurts because records are lost, attendance is not reliably tallied, and dues tracking is manual and error-prone.
Alternatives: (1) Lichess/Chess.com clubs — track online ratings and events but not in-person attendance or dues, and require online accounts; (2) Google Sheets — can track anything but has no local-first structure, no CSV export workflow, and no member/attendance/dues logic built in.
Why this wins: A local-first Python CLI stores everything in JSON files the organizer owns, exports CSV for spreadsheets, and requires no accounts, no internet, and no keys.
VERDICT: BUILD
