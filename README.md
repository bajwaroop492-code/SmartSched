# SmartSched — Smart Academic Management System (WEBSITE version)
## Almost fully Python — ONE Python file

The whole website is **`app.py` — one Python file**. There are **no
HTML files** in this project. Flask serves the site, and Python
functions inside `app.py` build every page (sidebar, cards, tables,
forms). The only non-Python text is a small block of CSS inside
`app.py` that decides the colours.

So the technology stack for your report is:

**Python + Flask + SQLite** (HTML/CSS only as page design inside the
Python file)

## Your real data is already inside

Click **✨ Load my real timetable** on the dashboard and it loads your
actual data — **B.E. CE Sem-1, Batch 2026, York U - ChitkaraU Fall 2026
(from 14 Sep 2026)**:

- **5 teachers:** Dr Pooja Mahajan (EVS), Dr Priya Sadana (Python),
  Dr Shivani Punj (Physics-I), Dr Madhu Aneja (DCA & Maths-I),
  Dr Preeti Sharma (SCM)
- **16 subjects with codes:** EVS (EVS), Python (PY), Physics-I (PHY),
  DCA (DCA), Maths-I (MTH), SCM (SCM), ASU (ASU) and FYC I
  (FYC I — both taught by Dr Priya Sadana to other classes, see below),
  TSS (TSS), BPT (BPT), Chemistry & Society and EVS (Global) (all four
  taught by Dr Pooja Mahajan to other classes, see below), FEE-II
  (FEE-II), OOPS-I (OOPS-I) and DBMS (DBMS) (all three taught by
  Dr Preeti Sharma in the evening to other groups, see below) and
  CE I (CE I) (taught by Dr Madhu Aneja to B.E. CST Sem-1 (ASU),
  see below). Only 6 of them are our class's subjects; the other 10
  belong to the teachers' other classes and show only on the Teacher
  Timetable pages.
  — tell me if your college uses different codes and I will change them
- **12 rooms:** Classroom (all classes), Turing Block Physics Lab
  (Friday's first two Physics lectures, 09:00 and 10:00), PB 708
  (Dr Priya Sadana's BE CST 3rd SEM classes), "Not specified"
  (placeholder for her ASU classes — the sheet gives no room),
  Escof305, Escof302, Escof406 and TG004A (Dr Shivani Punj's other
  classes), "Not specified (Pooja Mam)" (placeholder for Dr Pooja
  Mahajan's other classes — her sheet gives no room) and TG-103 and
  TG-210 (Dr Preeti Sharma's evening classes) and LH 304
  (Dr Madhu Aneja's ASU classes, Escoffier Block 3rd Floor).
  Only 2 of them are our class's rooms (Classroom and Turing Block
  Physics Lab); the other 10 belong to the teachers' other classes.
- **28 classes in the week for B.E. CE Sem-1** (Mon–Fri, 09:00 am –
  04:00 pm; lunch 01:00–02:00 pm, no class). The teachers' other
  classes (37 more: Priya 8, Shivani 8, Pooja 9, Preeti 8, Madhu 4)
  are stored too, but they show only on the Teacher Timetable pages
  — the Dashboard, the class timetable, Conflict Detection and
  Reports all show 28. Maths-I is for
  students with <65% in class 12 Maths.
- **Dr Priya Sadana's other classes (added 2 Dec 2026, from her own
  full-week timetable, Time_Table_Dr_Priya_Sadana_Updated):** besides
  her 8 Python classes, she also teaches ASU (Tue 09:00 & 10:00,
  Wed 02:00 pm, Fri 09:00 & 10:00) and FYC I to BE CST 3rd SEM in
  PB 708 (Mon 11:00, Thu 02:00 pm, Fri 11:00) — 8 more classes, so
  she has 16 in the week. They are in the app so that **free slots
  and clash checks are correct** — without them the app would wrongly
  say she is free at e.g. Tue 09:00. Her ASU batch and room are not
  on the sheet, so those show as "Other Classes" / "Not specified"
  until the real ones are known.
- **Dr Shivani Punj's other classes (added 3 Dec 2026, from her own
  full-week timetable photo, August–December 2026):** besides her 5
  Physics-I classes for our class, she also teaches Physics-I to
  BECST 3rd SEM (Mon 12:00 in Escof302, Tue 12:00 in Escof406,
  Wed 02:00 pm in Escof302, Thu 10:00 in Escof302, Fri 02:00 pm
  Physics Lab in TG004A) and to other 1st SEM sections (Mon 01:00 pm
  and Wed 10:00 & 11:00 in Escof305) — 8 more classes, so she has 13
  in the week. Thu 02:00 pm is not added twice: our class already has
  Physics-I at Thu 02:00 pm (her sheet calls it a Physics Lab in
  TG004A; the class sheet does not mark it as a lab — ask before
  changing it).
- **Dr Pooja Mahajan's other classes (added 3 Dec 2026, from her own
  full-week timetable, Dr._Pooja_Mahajan_July-December_2026.doc):**
  besides her 5 EVS classes for our class ("York – EVS": Mon 09:00,
  Tue 02:00–04:00 pm, Thu 09:00, Fri 12:00), she also teaches TSS
  (Mon 02:00–04:00 pm, Wed 09:00–10:00, Fri 11:00–12:00), BPT
  (Tue 09:45–11:25 am, Fri 01:50–03:30 pm), Chemistry & Society
  (Wed 10:30–11:40 am, Thu 10:30 am–01:00 pm, Fri 09:10–10:30 am)
  and EVS (Global) (Wed 02:00–04:10 pm) — 9 more classes, so she has
  14 in the week. Her sheet uses odd times (09:45, 10:30, 01:50 pm),
  so these rows keep their real times: free slots and clash checks
  use overlapping ranges, so they still work exactly. The weekly grid
  only has hourly rows, so an odd-time class does not appear in the
  grid — it shows in the full table below the grid. Her sheet gives
  no batch or room for these classes, so they show as "Other Classes
  (Pooja Mam)" / "Not specified (Pooja Mam)" until the real ones are
  known.
- **Dr Preeti Sharma's other classes (added 3 Dec 2026, from her own
  full-week timetable, Teacher_wise_Time_Table.pdf, page 18):** besides
  her 4 SCM classes for our class (Mon 02:00 & 03:00 pm, Wed 02:00 &
  03:00 pm), she also teaches in the EVENING (04:10–09:20 pm): FEE-II
  (Mon 06:40–07:30 pm to G-10 in TG-103, Tue 05:00–05:50 pm to G-14
  in TG-210, Tue 07:50–08:40 pm to G-10 in TG-103), OOPS-I (Mon
  07:50–08:40 pm to G-14 in TG-210, Thu 05:00–05:50 pm to G-10 in
  TG-103) and DBMS (Tue 06:40–07:30 pm to G-14 in TG-210, Wed
  05:50–06:40 pm to G-14 in TG-210, Fri 05:50–06:40 pm to G-10 in
  TG-103) — 8 more classes, so she has 12 in the week. Evening
  classes never overlap the daytime timetable, so they do not change
  any daytime free slot — but they show on her Teacher Timetable page
  and in the full table. (The weekly grid only has daytime hourly
  rows, so an evening class does not appear in the grid.)
- **Dr Madhu Aneja's other classes (added 3 Dec 2026, from her own
  full-week timetable, Time_Table_ASU_sem_1-_Dr_Madhu_Aneja):** besides
  her 6 DCA and Maths-I classes for our class, she also teaches CE I
  to B.E. CST Sem-1 (ASU) in LH 304 (Escoffier Block 3rd Floor) —
  Mon 10:00, Tue 11:00, Wed 11:00 and Thu 02:00 pm — 4 more classes,
  so she has 10 in the week. Her York sheet for our class matches the
  6 classes already in the app, except it shows Maths-I on Monday
  12:00 and nothing on Thursday 03:00 pm, while the class sheet shows
  Monday 12:00 blank and Maths-I on Thursday 03:00 pm — that
  mismatch is left as it is until the class sheet is confirmed.
- **Weekly grid, like your printed sheet:** the Timetable page shows
  the class timetable as a proper grid — days (Mon–Fri) across the
  top, periods (09:00–16:00) down the side, lunch marked 01:00–02:00
  pm, each cell showing the subject and teacher. Lab sessions are
  marked "(Lab)" — EVS (Lab) Tue 02:00 & 03:00 pm, Python (Lab) Wed
  09:00 & 10:00 and Thu 11:00 & 12:00, Physics-I (Lab) Fri 09:00 &
  10:00, Python (Lab) Fri 02:00 & 03:00 pm. The Teacher Timetable
  page shows the same grid for one teacher.
- **Timetable Maker** (sidebar, added 2 Dec 2026 at his teacher's
  request): you tell it the days (Mon–Fri tick boxes), how many
  lectures a day, how many free lectures a day, and tick the subjects
  (each subject brings its teacher) — it builds the timetable:
  lectures fill from 09:00 (01:00–02:00 pm lunch is always free),
  free lectures sit at the end of the day, subjects rotate
  round-robin so every teacher gets a fair share. The preview shows
  e.g. "5 days, 5 teachers, 5 lectures a day, 1 free a day
  (25 classes)" and a table; **Save this timetable** saves it and
  replaces that class's old timetable. Lectures + free lectures
  cannot be more than 6 a day.
- **Teacher Timetable page** (sidebar): pick a teacher and see only
  their own classes, day by day, plus a full table with Teacher Name,
  Subject, Day, Time, Class and Room — for example Dr Priya Sadana's
  page shows her 16 classes for the week (8 Python + 5 ASU + 3 FYC I). Every teacher row on
  the Teachers page also has a **Timetable** button that opens that
  teacher's timetable directly, and the **Reports & Analytics** page
  now has a Timetable column in the Teacher Workload table too.
  The Timetable page also has a class filter, so you can pick one
  class (e.g. B.E. CE Sem-1) and see only that class's week.
- **Teacher Leave & Adjustment** (sidebar, added 3 Dec 2026 at his
  teacher's request): if a teacher is absent or on leave, pick the
  teacher and the day — the app looks at every other teacher's
  timetable and suggests a free substitute for each of that teacher's
  classes that day. Teachers who teach the same subject are suggested
  first; if none is free, any free teacher is suggested instead.
  Inside each group the teacher with the most free lectures that day
  is picked automatically (you can still change any substitute before
  saving). Real example: Priya
  Mam absent on Tuesday → all 3 of her classes (ASU 09:00, ASU 10:00,
  Python 11:00) are covered by Preeti Mam, who has the most free
  lectures that day (7). The adjustment is for one day only — the real
  timetable does not change, it only records who covers which class,
  and the Dashboard shows that day's adjustments. (Note: in our data
  every subject has only one teacher, so a same-subject substitute
  can never be found yet — the app always falls back to a free
  teacher. If two teachers ever teach the same subject, the
  same-subject one will be suggested first.)
- **Clean, professional look:** days always run Monday to Friday
  (never Friday first), tables have dark blue headers, the page you
  are on is highlighted in the sidebar, and panels have a soft
  shadow.
- **18 evaluations from the Academic Planner (Dec 2026):** 2 Dec SCM
  CE12; 4 Dec Physics Continuous Lab Evaluation-7; 7 Dec Physics
  Problem Set-4; 8 Dec EVS CE-6; 9 Dec SCM CE13; 11 Dec EVS CSP-3,
  Python CE-4, Physics Final Project; 14 Dec SCM CE14 Part-1; 15 Dec
  DCA Exam-2; 16 Dec DCA HW-3, SCM CE14 Part-2; 17 Dec Python Final
  Project; 18 Dec EVS UQ-3, EVS FPE (full day), EVS CE-7 (In Lab);
  21 Dec Physics Test-2; 23 Dec DCA End term exam. The planner gives no times, so exams use
  09:00–12:00 (09:00–16:00 for the full-day FPE) — change the time on
  the Examinations page if your teacher announces a different one.
  22 Dec: no paper (confirmed).
  The dashboard shows the next evaluations coming up.
- **Faculty office hours** are shown on the dashboard too.

The button loads each part only once — clicking it again does nothing,
so nothing gets duplicated. If you loaded the older version before,
clicking it now adds only the missing parts (the teachers' other classes).

## What it does

- **Dashboard** — stat cards, today's classes, one-click demo data
- **Timetable** — add classes, clashes checked automatically
- **Timetable Maker** — tell it the days, lectures and free lectures,
  it builds the timetable for you
- **Teacher Timetable** — one teacher's own timetable, grid + table
- **Conflict Detection** — scans the whole timetable for teacher, room
  and class clashes
- **Free Slots** — free periods for any teacher on any day
- **Teachers / Students** — add, search, view, delete. Students have
  a **Roll Number** (not Section) — you can search by name, class or
  roll number too.
- **Examinations** — exam dates with room + invigilator clash checks
- **Attendance** — tick Present/Absent, percentages, low-attendance
  alerts below 75%
- **Reports** — teacher workload, classroom use, low attendance

## How the one-file design works

| Part of `app.py` | What it does |
| --- | --- |
| Section 1 — Database | Creates the SQLite tables (teachers, students, subjects, classrooms, timetable, exams, attendance) |
| Section 2 — Clash logic | Pure Python: `overlaps()`, `check_timetable_clashes()`, `find_free_slots()`, `attendance_percent()` |
| Section 3 — Page builder | `layout()` wraps every page in the sidebar + design; `stat_cards()` and `options()` build cards and dropdowns |
| Section 4 — Pages | One Python function per page (`dashboard()`, `teachers()`, `timetable()`, `exams()`, `attendance_page()`, `reports_page()` ...) |

## How to run (on your Mac)

```bash
cd SmartSched
pip3 install flask
python3 app.py
```

Then open in your browser:

```
http://127.0.0.1:5000
```

To stop the website, press `Ctrl + C` in the Terminal.

## First try (2 minutes)

1. Open the site, click **✨ Load my real timetable** — the Dashboard
   shows 5 teachers, 6 subjects, 2 rooms, 28 classes and 18 evaluations.
   (The 37 teachers' other classes load too, but they show only on the
   Teacher Timetable pages.)
2. Go to **Conflict Detection** — it should say "No clashes found",
   because your real timetable is clean.
3. Go to **Timetable** and try adding Monday 09:00–10:00 with
   Dr Pooja Mahajan again — the site blocks it and shows the clash
   message. That is the clash detection working on your real data.
4. Check **Friday** in the timetable — the first two Physics lectures
   show "Turing Block Physics Lab" as the room.
5. Check the **dashboard** — the next evaluation showing is
   2 Dec, SCM CE12. The **Examinations** page lists all 18, up to the
   DCA end term exam on 23 Dec.

## Files

| File | What it is |
| --- | --- |
| `app.py` | The whole website — database, logic, pages, everything |
| `requirements.txt` | Flask, the only thing to install |
| `smartsched.db` | Created automatically the first time you run `app.py` |

## If Flask will not install

```bash
pip3 install --break-system-packages flask
```

Or use a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install flask
python3 app.py
```
