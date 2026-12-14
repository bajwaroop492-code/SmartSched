# app.py — SmartSched as a WEBSITE, written (almost) fully in Python
# ----------------------------------------------------------------------
# This is ONE Python file — there are NO separate HTML files.
# Flask serves the website, and small Python functions below build
# every page (the sidebar, cards, tables and forms). All the real work
# — clash detection, free slots, attendance percentages — is Python.
#
# Run:   pip3 install flask
#        python3 app.py
# Then open in your browser:  http://127.0.0.1:5000
import os
import sqlite3
from datetime import date
from flask import Flask, request, redirect, url_for, flash, \
    get_flashed_messages

app = Flask(__name__)
app.secret_key = "smartsched-secret-key"  # needed for flash messages

# Sidebar logo: blue calendar with a tick (sent by the user) — embedded
# as base64 so the app stays a single file; no separate image file needed.
LOGO_DATA_URI = "data:image/png;base64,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"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "smartsched.db")

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
PERIODS = ["09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00"]

# ---- Real data from the user's timetable ----
# B.E. CE Sem-1, Batch 2026, York U - ChitkaraU Fall 2026 (from 14 Sep 2026)
# All classes are in the same room ("Classroom"), except Friday's first
# two Physics lectures, which are in the Turing Block Physics Lab.
# Lunch break is 01:00-02:00 pm every day (marked "x" — no class).
# * Maths-I is for students with <65% in class 12 Maths.
REAL_TEACHERS = [
    ("Dr Pooja Mahajan", "EVS"),
    ("Dr Priya Sadana", "Python"),
    ("Dr Shivani Punj", "Physics-I"),
    ("Dr Madhu Aneja", "DCA & Maths-I"),
    ("Dr Preeti Sharma", "SCM"),
]
# (subject name, subject code) — codes are short forms; change them if
# your college uses different codes.
REAL_SUBJECTS = [
    ("EVS", "EVS"),
    ("Python", "PY"),
    ("Physics-I", "PHY"),
    ("DCA", "DCA"),
    ("Maths-I", "MTH"),
    ("SCM", "SCM"),
    # ASU and FYC I are from Dr Priya Sadana's own full-week
    # timetable (Time_Table_Dr_Priya_Sadana_Updated) — she teaches
    # them to other classes, so they are not on the B.E. CE Sem-1
    # sheet, but they still make her busy.
    ("ASU", "ASU"),
    ("FYC I", "FYC I"),
    # TSS, BPT, Chemistry & Society and EVS (Global) are from
    # Dr Pooja Mahajan's own full-week timetable
    # (Dr._Pooja_Mahajan_July-December_2026.doc) — she teaches them
    # to other classes, so they are not on the B.E. CE Sem-1 sheet.
    ("TSS", "TSS"),
    ("BPT", "BPT"),
    ("Chemistry & Society", "Chemistry & Society"),
    ("EVS (Global)", "EVS (Global)"),
    # FEE-II, OOPS-I and DBMS are from Dr Preeti Sharma's own
    # full-week timetable (Teacher_wise_Time_Table.pdf, page 18) —
    # she teaches them in the evening to other groups (G-10, G-14),
    # so they are not on the B.E. CE Sem-1 sheet.
    ("FEE-II", "FEE-II"),
    ("OOPS-I", "OOPS-I"),
    ("DBMS", "DBMS"),
    # CE I is from Dr Madhu Aneja's own full-week timetable
    # (Time_Table_ASU_sem_1-_Dr_Madhu_Aneja) — she teaches it to
    # B.E. CST Sem-1 (ASU) in LH 304, so it is not on the B.E. CE
    # Sem-1 sheet, but it still makes her busy.
    ("CE I", "CE I"),
]
REAL_ROOMS = [("Classroom", 60), ("Turing Block Physics Lab", 40),
              ("PB 708", 60), ("Not specified", 0),
              ("Escof305", 0), ("Escof302", 0), ("Escof406", 0),
              ("TG004A", 0), ("Not specified (Pooja Mam)", 0),
              ("TG-103", 0), ("TG-210", 0), ("LH 304", 0)]
# (class, day, start, end, teacher name, subject name, room)
REAL_TIMETABLE = [
    # Monday
    ("B.E. CE Sem-1", "Monday", "09:00", "10:00", "Dr Pooja Mahajan", "EVS", "Classroom", False),
    ("B.E. CE Sem-1", "Monday", "10:00", "11:00", "Dr Priya Sadana", "Python", "Classroom", False),
    ("B.E. CE Sem-1", "Monday", "11:00", "12:00", "Dr Shivani Punj", "Physics-I", "Classroom", False),
    ("B.E. CE Sem-1", "Monday", "14:00", "15:00", "Dr Preeti Sharma", "SCM", "Classroom", False),
    ("B.E. CE Sem-1", "Monday", "15:00", "16:00", "Dr Preeti Sharma", "SCM", "Classroom", False),
    # Tuesday — EVS 02:00 and 03:00 pm are lab sessions.
    ("B.E. CE Sem-1", "Tuesday", "09:00", "10:00", "Dr Madhu Aneja", "DCA", "Classroom", False),
    ("B.E. CE Sem-1", "Tuesday", "10:00", "11:00", "Dr Shivani Punj", "Physics-I", "Classroom", False),
    ("B.E. CE Sem-1", "Tuesday", "11:00", "12:00", "Dr Priya Sadana", "Python", "Classroom", False),
    ("B.E. CE Sem-1", "Tuesday", "12:00", "13:00", "Dr Madhu Aneja", "Maths-I", "Classroom", False),
    ("B.E. CE Sem-1", "Tuesday", "14:00", "15:00", "Dr Pooja Mahajan", "EVS", "Classroom", True),
    ("B.E. CE Sem-1", "Tuesday", "15:00", "16:00", "Dr Pooja Mahajan", "EVS", "Classroom", True),
    # Wednesday — DCA is at 12:00-01:00 (11:00-12:00 is blank),
    # not 11:00 as first read. Python 09:00 and 10:00 are lab sessions.
    ("B.E. CE Sem-1", "Wednesday", "09:00", "10:00", "Dr Priya Sadana", "Python", "Classroom", True),
    ("B.E. CE Sem-1", "Wednesday", "10:00", "11:00", "Dr Priya Sadana", "Python", "Classroom", True),
    ("B.E. CE Sem-1", "Wednesday", "12:00", "13:00", "Dr Madhu Aneja", "DCA", "Classroom", False),
    ("B.E. CE Sem-1", "Wednesday", "14:00", "15:00", "Dr Preeti Sharma", "SCM", "Classroom", False),
    ("B.E. CE Sem-1", "Wednesday", "15:00", "16:00", "Dr Preeti Sharma", "SCM", "Classroom", False),
    # Thursday — Python 11:00 and 12:00 are lab sessions.
    ("B.E. CE Sem-1", "Thursday", "09:00", "10:00", "Dr Pooja Mahajan", "EVS", "Classroom", False),
    ("B.E. CE Sem-1", "Thursday", "10:00", "11:00", "Dr Madhu Aneja", "DCA", "Classroom", False),
    ("B.E. CE Sem-1", "Thursday", "11:00", "12:00", "Dr Priya Sadana", "Python", "Classroom", True),
    ("B.E. CE Sem-1", "Thursday", "12:00", "13:00", "Dr Priya Sadana", "Python", "Classroom", True),
    ("B.E. CE Sem-1", "Thursday", "14:00", "15:00", "Dr Shivani Punj", "Physics-I", "Classroom", False),
    ("B.E. CE Sem-1", "Thursday", "15:00", "16:00", "Dr Madhu Aneja", "Maths-I", "Classroom", False),
    # Friday — first two Physics lectures are in the Turing Block Physics Lab.
    # Physics 09:00 and 10:00 and Python 02:00 and 03:00 pm are lab sessions.
    ("B.E. CE Sem-1", "Friday", "09:00", "10:00", "Dr Shivani Punj", "Physics-I", "Turing Block Physics Lab", True),
    ("B.E. CE Sem-1", "Friday", "10:00", "11:00", "Dr Shivani Punj", "Physics-I", "Turing Block Physics Lab", True),
    ("B.E. CE Sem-1", "Friday", "11:00", "12:00", "Dr Madhu Aneja", "DCA", "Classroom", False),
    ("B.E. CE Sem-1", "Friday", "12:00", "13:00", "Dr Pooja Mahajan", "EVS", "Classroom", False),
    ("B.E. CE Sem-1", "Friday", "14:00", "15:00", "Dr Priya Sadana", "Python", "Classroom", True),
    ("B.E. CE Sem-1", "Friday", "15:00", "16:00", "Dr Priya Sadana", "Python", "Classroom", True),
]
# ---- Dr Priya Sadana's OTHER classes (her full-week timetable) ----
# From Time_Table_Dr_Priya_Sadana_Updated (aSc Timetables, 13-07-2026).
# Her 8 Python classes for B.E. CE Sem-1 are already in REAL_TIMETABLE
# above — and they match this sheet exactly, which is how we know the
# sheet is the right one. These 8 extra classes are the ones the class
# sheet does NOT show:
#   ASU (5): Tue 09:00, Tue 10:00, Wed 14:00, Fri 09:00, Fri 10:00
#   FYC I to BE CST 3rd SEM, room PB 708 (3): Mon 11:00, Thu 14:00,
#   Fri 11:00
# The sheet does NOT say which class ASU is taught to, or in which
# room, so those two use the placeholders "Other Classes" and
# "Not specified" — change them when the real batch and room are known.
# (class, day, start, end, teacher name, subject name, room)
REAL_EXTRA_TIMETABLE = [
    ("Other Classes", "Tuesday", "09:00", "10:00", "Dr Priya Sadana", "ASU", "Not specified", False),
    ("Other Classes", "Tuesday", "10:00", "11:00", "Dr Priya Sadana", "ASU", "Not specified", False),
    ("Other Classes", "Wednesday", "14:00", "15:00", "Dr Priya Sadana", "ASU", "Not specified", False),
    ("Other Classes", "Friday", "09:00", "10:00", "Dr Priya Sadana", "ASU", "Not specified", False),
    ("Other Classes", "Friday", "10:00", "11:00", "Dr Priya Sadana", "ASU", "Not specified", False),
    ("BE CST 3rd SEM", "Monday", "11:00", "12:00", "Dr Priya Sadana", "FYC I", "PB 708", False),
    ("BE CST 3rd SEM", "Thursday", "14:00", "15:00", "Dr Priya Sadana", "FYC I", "PB 708", False),
    ("BE CST 3rd SEM", "Friday", "11:00", "12:00", "Dr Priya Sadana", "FYC I", "PB 708", False),
]
# Dr Shivani Punj's other classes, from her own full-week timetable
# (photo, August-December 2026, Chitkara University). Her 5 Physics-I
# classes for our class (Mon 11:00, Tue 10:00, Thu 14:00, Fri 09:00
# and Fri 10:00) are already in REAL_TIMETABLE above — these 8 are
# the extra ones. The Mon 13:00, Wed 10:00 and Wed 11:00 classes say
# "BECST 1st SEM" but they are other sections: our class has lunch at
# Mon 13:00, Python lab at Wed 10:00 and nothing at Wed 11:00.
# Thu 14:00 is NOT added here — our class already has Physics-I at
# Thu 14:00 in REAL_TIMETABLE (her sheet calls it a Physics Lab in
# TG004A; the class sheet does not mark it as a lab).
# (class, day, start, end, teacher name, subject name, room)
REAL_EXTRA_TIMETABLE_SHIVANI = [
    ("BECST 3rd SEM", "Monday", "12:00", "13:00", "Dr Shivani Punj", "Physics-I", "Escof302", False),
    ("BECST 1st SEM", "Monday", "13:00", "14:00", "Dr Shivani Punj", "Physics-I", "Escof305", False),
    ("BECST 3rd SEM", "Tuesday", "12:00", "13:00", "Dr Shivani Punj", "Physics-I", "Escof406", False),
    ("BECST 1st SEM", "Wednesday", "10:00", "11:00", "Dr Shivani Punj", "Physics-I", "Escof305", False),
    ("BECST 1st SEM", "Wednesday", "11:00", "12:00", "Dr Shivani Punj", "Physics-I", "Escof305", False),
    ("BECST 3rd SEM", "Wednesday", "14:00", "15:00", "Dr Shivani Punj", "Physics-I", "Escof302", False),
    ("BECST 3rd SEM", "Thursday", "10:00", "11:00", "Dr Shivani Punj", "Physics-I", "Escof302", False),
    ("BECST 3rd SEM", "Friday", "14:00", "15:00", "Dr Shivani Punj", "Physics-I", "TG004A", True),
]
# Dr Pooja Mahajan's other classes, from her own full-week timetable
# (Dr._Pooja_Mahajan_July-December_2026.doc). Her 5 EVS classes for
# our class ("York - EVS": Mon 09:00, Tue 14:00-16:00, Thu 09:00,
# Fri 12:00) are already in REAL_TIMETABLE above — these 9 are the
# extra ones. Her sheet uses odd times (09:45, 10:30, 1:50 pm), so
# these rows keep their real start/end times: free slots and clash
# checks use overlapping ranges, so they still work exactly. The
# weekly grid only has hourly rows, so an odd-time class does not
# appear in the grid — it shows in the full table below the grid.
# Her sheet gives no batch or room for these classes, so they use
# the placeholders "Other Classes (Pooja Mam)" and
# "Not specified (Pooja Mam)" — change them when the real batch and
# room are known. (The "10:30 pm" times in her sheet are read as
# 10:30 am.)
# (class, day, start, end, teacher name, subject name, room)
REAL_EXTRA_TIMETABLE_POOJA = [
    ("Other Classes (Pooja Mam)", "Monday", "14:00", "16:00", "Dr Pooja Mahajan", "TSS", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Tuesday", "09:45", "11:25", "Dr Pooja Mahajan", "BPT", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Wednesday", "09:00", "10:00", "Dr Pooja Mahajan", "TSS", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Wednesday", "10:30", "11:40", "Dr Pooja Mahajan", "Chemistry & Society", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Wednesday", "14:00", "16:10", "Dr Pooja Mahajan", "EVS (Global)", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Thursday", "10:30", "13:00", "Dr Pooja Mahajan", "Chemistry & Society", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Friday", "09:10", "10:30", "Dr Pooja Mahajan", "Chemistry & Society", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Friday", "11:00", "12:00", "Dr Pooja Mahajan", "TSS", "Not specified (Pooja Mam)", False),
    ("Other Classes (Pooja Mam)", "Friday", "13:50", "15:30", "Dr Pooja Mahajan", "BPT", "Not specified (Pooja Mam)", False),
]
# Dr Preeti Sharma's other classes, from her own full-week timetable
# (Teacher_wise_Time_Table.pdf, page 18, generated 29-06-2026). Her
# 4 SCM classes for our class (Mon 14:00, Mon 15:00, Wed 14:00,
# Wed 15:00) are already in REAL_TIMETABLE above — these 8 are the
# extra ones. They are EVENING classes (4:10 pm to 9:20 pm), so they
# never overlap the daytime timetable: they do not change any daytime
# free slot, but they show on her Teacher Timetable page and in the
# full table. The weekly grid only has daytime hourly rows, so an
# evening class does not appear in the grid — it shows in the full
# table below the grid. Times below are converted to 24-hour clock.
# (class, day, start, end, teacher name, subject name, room)
REAL_EXTRA_TIMETABLE_PREETI = [
    ("G-10", "Monday", "18:40", "19:30", "Dr Preeti Sharma", "FEE-II", "TG-103", False),
    ("G-14", "Monday", "19:50", "20:40", "Dr Preeti Sharma", "OOPS-I", "TG-210", False),
    ("G-14", "Tuesday", "17:00", "17:50", "Dr Preeti Sharma", "FEE-II", "TG-210", False),
    ("G-14", "Tuesday", "18:40", "19:30", "Dr Preeti Sharma", "DBMS", "TG-210", False),
    ("G-10", "Tuesday", "19:50", "20:40", "Dr Preeti Sharma", "FEE-II", "TG-103", False),
    ("G-14", "Wednesday", "17:50", "18:40", "Dr Preeti Sharma", "DBMS", "TG-210", False),
    ("G-10", "Thursday", "17:00", "17:50", "Dr Preeti Sharma", "OOPS-I", "TG-103", False),
    ("G-10", "Friday", "17:50", "18:40", "Dr Preeti Sharma", "DBMS", "TG-103", False),
]
# Dr Madhu Aneja's other classes — from her ASU full-week timetable
# (Time_Table_ASU_sem_1-_Dr_Madhu_Aneja, B.E. CST Sem-1, LH 304).
# Her York sheet (B.E. CE Sem-1) matches the 6 classes already in
# the app, except it shows Maths-I on Monday 12:00 and nothing on
# Thursday 15:00, while the class sheet shows Monday 12:00 blank
# and Maths-I on Thursday 15:00 — that mismatch is left as it is
# until the user confirms which sheet is right.
REAL_EXTRA_TIMETABLE_MADHU = [
    ("B.E. CST Sem-1 (ASU)", "Monday", "10:00", "11:00", "Dr Madhu Aneja", "CE I", "LH 304", False),
    ("B.E. CST Sem-1 (ASU)", "Tuesday", "11:00", "12:00", "Dr Madhu Aneja", "CE I", "LH 304", False),
    ("B.E. CST Sem-1 (ASU)", "Wednesday", "11:00", "12:00", "Dr Madhu Aneja", "CE I", "LH 304", False),
    ("B.E. CST Sem-1 (ASU)", "Thursday", "14:00", "15:00", "Dr Madhu Aneja", "CE I", "LH 304", False),
]
# Class names used ONLY by the teachers' other classes. These rows stay
# in the timetable table — free slots, clash checks and Leave need the
# teacher's full week — but they are NOT part of our class timetable:
# the Dashboard, Timetable page, weekly grid, Conflict Detection and
# Reports only ever show the class timetable. The other classes are
# visible only on the Teacher Timetable page.
EXTRA_CLASS_NAMES = sorted({
    cls for extra_list in (REAL_EXTRA_TIMETABLE,
                           REAL_EXTRA_TIMETABLE_SHIVANI,
                           REAL_EXTRA_TIMETABLE_POOJA,
                           REAL_EXTRA_TIMETABLE_PREETI,
                           REAL_EXTRA_TIMETABLE_MADHU)
    for cls, *_ in extra_list})


def class_only_clause(prefix=""):
    """SQL fragment (+ args) that keeps only our class timetable rows,
    hiding the teachers' other classes (EXTRA_CLASS_NAMES)."""
    col = prefix + "class_name"
    frag = col + " NOT IN (" + ",".join("?" for _ in EXTRA_CLASS_NAMES) + ")"
    return frag, tuple(EXTRA_CLASS_NAMES)
# Faculty office hours from the timetable sheet
OFFICE_HOURS = [
    ("Monday", "1:00 pm - 2:00 pm", "Dr Shivani Punj", "Physics-I"),
    ("Thursday", "1:00 pm - 2:00 pm", "Dr Priya Sadana", "Python"),
    ("Thursday", "1:00 pm - 2:00 pm", "Dr Madhu Aneja", "DCA"),
    ("Friday", "12:00 pm - 1:00 pm", "Dr Pooja Mahajan", "EVS (Lab / Help Hub / Office Hour)"),
    ("Friday", "1:00 pm - 2:00 pm", "Dr Preeti Sharma", "SCM"),
]

# ---- Real evaluations from the Academic Planner (Dec 2026) ----
# Academic Planner YorkU - BE CST Batch 2026 Sem 1, 01-Dec to 24-Dec-2026.
# The planner gives dates and titles but NO times, rooms or invigilators,
# so exams use 09:00-12:00 (09:00-16:00 for the full-day FPE) in the
# Classroom, with the subject's teacher as invigilator. Change the time
# on the Examinations page if your teacher announces a different one.
# 22-Dec-2026: confirmed — no paper that day (the planner just says "xx").
# (date, subject, title, start, end)
REAL_EXAMS = [
    ("2026-12-02", "SCM", "CE12", "09:00", "12:00"),
    ("2026-12-04", "Physics-I", "Continuous Lab Evaluation-7", "09:00", "12:00"),
    ("2026-12-07", "Physics-I", "Problem Set-4 (in-class test)", "09:00", "12:00"),
    ("2026-12-08", "EVS", "CE-6", "09:00", "12:00"),
    ("2026-12-09", "SCM", "CE13", "09:00", "12:00"),
    ("2026-12-11", "EVS", "CSP-3", "09:00", "12:00"),
    ("2026-12-11", "Python", "CE-4", "09:00", "12:00"),
    ("2026-12-11", "Physics-I", "Final Project", "09:00", "12:00"),
    ("2026-12-14", "SCM", "CE14 - Task 2.0 Final Evaluation (Part - 1)", "09:00", "12:00"),
    ("2026-12-15", "DCA", "Exam-2", "09:00", "12:00"),
    ("2026-12-16", "DCA", "HW-3", "09:00", "12:00"),
    ("2026-12-16", "SCM", "CE14 - Task 2.0 Final Evaluation (Part - 2)", "09:00", "12:00"),
    ("2026-12-17", "Python", "Final Project", "09:00", "12:00"),
    ("2026-12-18", "EVS", "UQ-3", "09:00", "12:00"),
    ("2026-12-18", "EVS", "FPE (full day)", "09:00", "16:00"),
    ("2026-12-18", "EVS", "CE-7 (In Lab)", "09:00", "12:00"),
    ("2026-12-21", "Physics-I", "Test-2", "09:00", "12:00"),
    ("2026-12-23", "DCA", "End term exam", "09:00", "12:00"),
]
# Which teacher invigilates each subject's exams.
SUBJECT_TEACHER = {
    "EVS": "Dr Pooja Mahajan",
    "Python": "Dr Priya Sadana",
    "Physics-I": "Dr Shivani Punj",
    "DCA": "Dr Madhu Aneja",
    "Maths-I": "Dr Madhu Aneja",
    "SCM": "Dr Preeti Sharma",
    "ASU": "Dr Priya Sadana",
    "FYC I": "Dr Priya Sadana",
    "TSS": "Dr Pooja Mahajan",
    "BPT": "Dr Pooja Mahajan",
    "Chemistry & Society": "Dr Pooja Mahajan",
    "EVS (Global)": "Dr Pooja Mahajan",
    "FEE-II": "Dr Preeti Sharma",
    "OOPS-I": "Dr Preeti Sharma",
    "DBMS": "Dr Preeti Sharma",
    "CE I": "Dr Madhu Aneja",
}


# ================= 1. DATABASE (Python + SQLite) =================
def init_db():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
        teacher_name TEXT NOT NULL, department TEXT)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT NOT NULL, class_name TEXT,
        roll_number TEXT)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subjects (
        subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject_name TEXT NOT NULL, subject_code TEXT)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS classrooms (
        room_id INTEGER PRIMARY KEY AUTOINCREMENT,
        room_name TEXT NOT NULL, capacity INTEGER)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS timetable (
        timetable_id INTEGER PRIMARY KEY AUTOINCREMENT,
        class_name TEXT NOT NULL, day TEXT NOT NULL,
        start_time TEXT NOT NULL, end_time TEXT NOT NULL,
        teacher_id INTEGER, subject_id INTEGER, room_id INTEGER,
        is_lab INTEGER DEFAULT 0)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS exams (
        exam_id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject_id INTEGER, class_name TEXT NOT NULL,
        exam_date TEXT NOT NULL, start_time TEXT NOT NULL,
        end_time TEXT NOT NULL, room_id INTEGER, invigilator_id INTEGER,
        exam_title TEXT)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER, subject_id INTEGER, class_name TEXT NOT NULL,
        att_date TEXT NOT NULL, status TEXT NOT NULL)""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS adjustments (
        adjustment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        day TEXT NOT NULL, leave_date TEXT,
        class_name TEXT NOT NULL, subject_id INTEGER,
        start_time TEXT NOT NULL, end_time TEXT NOT NULL,
        absent_teacher_id INTEGER, substitute_teacher_id INTEGER,
        room_id INTEGER)""")
    connection.commit()
    # If the subjects table was created by an older version without a
    # subject_code column, add it now (so old databases keep working).
    cols = [row[1] for row in cursor.execute("PRAGMA table_info(subjects)")]
    if "subject_code" not in cols:
        cursor.execute("ALTER TABLE subjects ADD COLUMN subject_code TEXT")
        connection.commit()
    # Same for the exam title column (added with the December evaluations).
    cols = [row[1] for row in cursor.execute("PRAGMA table_info(exams)")]
    if "exam_title" not in cols:
        cursor.execute("ALTER TABLE exams ADD COLUMN exam_title TEXT")
        connection.commit()
    # And the lab-session flag on the timetable (added with the weekly grid).
    cols = [row[1] for row in cursor.execute("PRAGMA table_info(timetable)")]
    if "is_lab" not in cols:
        cursor.execute("ALTER TABLE timetable "
                       "ADD COLUMN is_lab INTEGER DEFAULT 0")
        connection.commit()
    # Roll number replaces Section on the Students page.
    cols = [row[1] for row in cursor.execute("PRAGMA table_info(students)")]
    if "roll_number" not in cols:
        cursor.execute("ALTER TABLE students ADD COLUMN roll_number TEXT")
        connection.commit()
    connection.close()


def query(sql, args=(), one=False):
    """Run one SQL query and return the rows (as dictionaries)."""
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute(sql, args)
    rows = cursor.fetchall()
    connection.commit()
    connection.close()
    return (rows[0] if rows else None) if one else rows


def count(table):
    row = query("SELECT COUNT(*) AS n FROM " + table, one=True)
    return row["n"]


# ================= 2. CLASH LOGIC (pure Python) =================
def overlaps(start1, end1, start2, end2):
    """True if two time ranges overlap (times are 'HH:MM' strings)."""
    return start1 < end2 and end1 > start2


def check_timetable_clashes(class_name, day, start, end, teacher_id, room_id):
    """Check a new class against the saved timetable.
    Returns a list of clash messages (empty list = no clash)."""
    rows = query(
        "SELECT t.class_name, t.start_time, t.end_time, t.teacher_id, "
        "t.room_id, te.teacher_name, r.room_name FROM timetable t "
        "LEFT JOIN teachers te ON t.teacher_id = te.teacher_id "
        "LEFT JOIN classrooms r ON t.room_id = r.room_id WHERE t.day = ?",
        (day,))
    clashes = []
    for row in rows:
        if not overlaps(start, end, row["start_time"], row["end_time"]):
            continue
        if teacher_id and row["teacher_id"] == teacher_id:
            clashes.append(
                "Teacher clash: " + row["teacher_name"] + " already teaches "
                + row["class_name"] + " at " + row["start_time"] + "–"
                + row["end_time"] + " on " + day)
        if room_id and row["room_id"] == room_id:
            clashes.append(
                "Room clash: " + (row["room_name"] or "Room")
                + " is already booked for " + row["class_name"] + " at "
                + row["start_time"] + "–" + row["end_time"] + " on " + day)
        if row["class_name"] == class_name:
            clashes.append(
                "Class clash: " + class_name + " already has a class at "
                + row["start_time"] + "–" + row["end_time"] + " on " + day)
    return clashes


def find_free_slots(teacher_id, day):
    """Free one-hour slots for a teacher on a given day."""
    rows = query("SELECT start_time, end_time FROM timetable "
                 "WHERE teacher_id = ? AND day = ?", (teacher_id, day))
    free = []
    for start in PERIODS:
        end = "%02d:00" % (int(start[:2]) + 1)
        if not any(overlaps(start, end, r["start_time"], r["end_time"])
                   for r in rows):
            free.append(start + " – " + end)
    return free


def teacher_is_free(teacher_id, day, start, end):
    """True if the teacher has no class overlapping (start, end) that day."""
    rows = query("SELECT start_time, end_time FROM timetable "
                 "WHERE teacher_id = ? AND day = ?", (teacher_id, day))
    return not any(overlaps(start, end, r["start_time"], r["end_time"])
                   for r in rows)


def find_substitutes(absent_teacher_id, day, start, end, subject_id):
    """Free teachers for one class slot, same-subject teachers first.
    Returns (same_subject_free, other_free) — each a list of teacher rows.
    A teacher 'teaches' a subject if they have any timetable row for it.
    Inside each group the teacher with the most free lectures that day
    comes first, so the first suggestion is the least-loaded free
    teacher and the user does not have to pick one by hand."""
    same, others = [], []
    for t in query("SELECT * FROM teachers ORDER BY teacher_name"):
        if t["teacher_id"] == absent_teacher_id:
            continue
        if not teacher_is_free(t["teacher_id"], day, start, end):
            continue
        teaches = query("SELECT * FROM timetable WHERE teacher_id = ? "
                        "AND subject_id = ? LIMIT 1",
                        (t["teacher_id"], subject_id), one=True)
        (same if teaches else others).append(t)
    # Most free lectures that day first (least-loaded teacher first).
    counts = {}
    def n_free(t):
        tid = t["teacher_id"]
        if tid not in counts:
            counts[tid] = len(find_free_slots(tid, day))
        return counts[tid]
    same.sort(key=lambda t: -n_free(t))
    others.sort(key=lambda t: -n_free(t))
    return same, others


def attendance_percent(student_id):
    """Attendance % for one student (None if never marked)."""
    total = query("SELECT COUNT(*) AS n FROM attendance WHERE student_id = ?",
                  (student_id,), one=True)["n"]
    if total == 0:
        return None
    present = query(
        "SELECT COUNT(*) AS n FROM attendance WHERE student_id = ? "
        "AND status = 'Present'", (student_id,), one=True)["n"]
    return round(present / total * 100, 1)


# ================= 3. PAGE BUILDER (Python builds the HTML) =================
# The CSS below is the only design code — everything else on the page
# (sidebar, cards, tables, forms) is built by Python functions.
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Arial, sans-serif; background: #F4F6FA;
       color: #1F2A44; display: flex; min-height: 100vh; }
.sidebar { width: 230px; background: #243B64; color: white;
           padding: 25px 0; flex-shrink: 0; }
.sidebar h1 { font-size: 24px; padding: 0 20px; }
.sidebar h1 img.logo-img { width: 38px; height: 38px; vertical-align: middle; border-radius: 9px; margin-right: 8px; }
.sidebar p { color: #B9C6DD; font-size: 13px; padding: 5px 20px 25px; }
.sidebar a { display: block; color: white; text-decoration: none;
             padding: 12px 20px; font-size: 15px;
             border-left: 4px solid transparent; }
.sidebar a:hover { background: #1B2E4E; }
.sidebar a.active { background: #1B2E4E; border-left: 4px solid #0E9F8A; }
.sidebar .tip { color: #8FA3C4; font-size: 12px; padding: 25px 20px;
                line-height: 1.6; }
.main { flex: 1; padding: 25px 30px; max-width: 1100px; }
h2 { font-size: 26px; color: #243B64; }
.subtitle { color: #6B7A90; margin: 5px 0 20px; }
.cards { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 20px; }
.card { background: white; border: 1px solid #D9E0EC; border-radius: 10px;
        padding: 18px 22px; min-width: 150px; flex: 1;
        box-shadow: 0 1px 3px rgba(31,42,68,.06); }
.card .big { font-size: 30px; font-weight: bold; color: #243B64; }
.card .label { color: #6B7A90; font-size: 14px; }
.panel { background: white; border: 1px solid #D9E0EC; border-radius: 10px;
         padding: 20px; margin-bottom: 20px;
         box-shadow: 0 1px 3px rgba(31,42,68,.06); }
.panel h3 { margin-bottom: 12px; color: #243B64; }
.panel h4 { margin: 14px 0 4px; color: #243B64; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; padding: 10px 8px;
         border-bottom: 1px solid #E8EDF5; font-size: 14px;
         vertical-align: top; }
th { background: #243B64; color: white; }
tbody tr:nth-child(even) td { background: #F8FAFD; }
.day-row td { background: #EAF0F8; font-weight: bold; color: #243B64; }
.form-grid { display: grid;
             grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
             gap: 12px; margin-bottom: 12px; }
.field label { display: block; font-weight: bold; font-size: 13px;
               margin-bottom: 4px; }
.field input, .field select { width: 100%; margin: 0; }
.field input[type='checkbox'] { width: auto; margin-right: 6px; }
input, select { padding: 9px 10px; font-size: 14px;
                border: 1px solid #D9E0EC; border-radius: 6px;
                margin: 4px 8px 4px 0; }
label { font-weight: bold; font-size: 13px; }
.btn { display: inline-block; background: #243B64; color: white; border: none;
       padding: 10px 20px; font-size: 14px; border-radius: 6px;
       cursor: pointer; text-decoration: none; margin: 6px 6px 6px 0; }
.btn:hover { background: #1B2E4E; }
.btn.green { background: #1E9E6A; }
.btn.green:hover { background: #17855A; }
.btn.red { background: #C0392B; }
.btn.red:hover { background: #A93226; }
.btn.amber { background: #E67E22; }
.btn.amber:hover { background: #CA6F1E; }
.flash { padding: 12px 16px; border-radius: 6px; margin-bottom: 15px;
         font-size: 14px; }
.flash.success { background: #D5F5E3; color: #1E7A4C; }
.flash.error { background: #FADBD8; color: #922B21; }
.ok { color: #1E9E6A; font-weight: bold; }
.bad { color: #C0392B; font-weight: bold; }
.row { line-height: 1.9; }
"""


def layout(title, body):
    """Wrap any page content in the sidebar + design. One function,
    used by every page — so the layout is written once, in Python."""
    flashes = "".join(
        '<div class="flash ' + cat + '">' + msg + '</div>'
        for cat, msg in get_flashed_messages(with_categories=True))
    def nav(href, label, page):
        active = " class='active'" if title == page else ""
        return "<a href='" + href + "'" + active + ">" + label + "</a>"
    return ("<!DOCTYPE html><html><head><meta charset='UTF-8'>"
            "<meta name='viewport' content='width=device-width,"
            " initial-scale=1.0'>"
            "<title>SmartSched — " + title + "</title>"
            "<style>" + CSS + "</style></head><body>"
            "<div class='sidebar'><h1><img class='logo-img' src='" + LOGO_DATA_URI + "' alt='SmartSched logo'>SmartSched</h1>"
            "<p>Smart Academic<br>Management System</p>"
            + nav("/", "🏠 Dashboard", "Dashboard")
            + nav("/timetable", "🗓 Timetable", "Timetable")
            + nav("/timetable-maker", "🛠 Timetable Maker",
                  "Timetable Maker")
            + nav("/teacher-timetable", "👩‍🏫 Teacher Timetable",
                  "Teacher Timetable")
            + nav("/conflicts", "⚠ Conflict Detection",
                  "Conflict Detection")
            + nav("/teachers", "👩‍🏫 Teachers", "Teachers")
            + nav("/students", "🎓 Students", "Students")
            + nav("/exams", "📝 Examinations", "Examinations")
            + nav("/attendance", "✅ Attendance", "Attendance")
            + nav("/reports", "📊 Reports &amp; Analytics", "Reports")
            + nav("/leave", "🔄 Leave &amp; Adjustment", "Leave")
            + "<div class='tip'>Tip: add teachers, subjects and rooms "
            "first — or click 'Load my real timetable' on the dashboard — then "
            "build the timetable.</div></div>"
            "<div class='main'>" + flashes + body + "</div>"
            "</body></html>")


def stat_cards(stats):
    """The row of number cards on the dashboard and reports pages."""
    cards = ""
    for label, value in stats:
        cards += ("<div class='card'><div class='big'>" + str(value)
                  + "</div><div class='label'>" + label + "</div></div>")
    return "<div class='cards'>" + cards + "</div>"


def options(rows, id_key, name_key, extra=""):
    """Build <option> tags for a dropdown from database rows."""
    html = "<option value=''>— Pick —</option>"
    for row in rows:
        html += ("<option value='" + str(row[id_key]) + "'>"
                 + row[name_key] + extra + "</option>")
    return html


WEEK_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
GRID_SLOTS = [("09:00", "10:00"), ("10:00", "11:00"), ("11:00", "12:00"),
              ("12:00", "13:00"), ("13:00", "14:00"), ("14:00", "15:00"),
              ("15:00", "16:00")]


def subject_label(row):
    """Subject name with (Lab) added for lab sessions."""
    name = row["subject_name"] or ""
    try:
        lab = row["is_lab"]
    except (KeyError, IndexError):
        lab = 0
    if lab:
        name += " (Lab)"
    return name


def week_grid(rows, cell_text):
    """A proper weekly grid: days as columns, periods as rows, lunch
    marked 01:00-02:00 pm. cell_text(row) builds one filled cell."""
    lookup = {(r["day"], r["start_time"]): r for r in rows}
    html = ("<table><tr><th>Time</th>"
            + "".join("<th>" + d + "</th>" for d in WEEK_DAYS) + "</tr>")
    for start, end in GRID_SLOTS:
        html += "<tr><td><b>" + start + "–" + end + "</b></td>"
        for day in WEEK_DAYS:
            if start == "13:00":
                html += "<td>🍽 Lunch</td>"
                continue
            row = lookup.get((day, start))
            if row:
                html += "<td>" + cell_text(row) + "</td>"
            else:
                html += "<td>—</td>"
        html += "</tr>"
    return html + "</table>"


def page_stats():
    # Only our class timetable counts here — the teachers' other
    # classes are visible only on the Teacher Timetable page.
    where, args = class_only_clause()
    n_classes = query("SELECT COUNT(*) AS n FROM timetable WHERE " + where,
                      args, one=True)["n"]
    n_subjects = query("SELECT COUNT(DISTINCT subject_id) AS n "
                       "FROM timetable WHERE " + where, args, one=True)["n"]
    n_rooms = query("SELECT COUNT(DISTINCT room_id) AS n FROM timetable "
                    "WHERE " + where, args, one=True)["n"]
    return [("👩‍🏫 Teachers", count("teachers")),
            ("🎓 Students", count("students")),
            ("📚 Subjects", n_subjects),
            ("🗓 Classes / week", n_classes),
            ("📝 Exams", count("exams"))]


# ================= 4. PAGES (one Python function per page) =================
@app.route("/")
def dashboard():
    today = date.today().strftime("%A")
    _where, _args = class_only_clause("t.")
    today_classes = query(
        "SELECT t.class_name, t.start_time, t.end_time, s.subject_name, "
        "te.teacher_name, r.room_name FROM timetable t "
        "LEFT JOIN subjects s ON t.subject_id = s.subject_id "
        "LEFT JOIN teachers te ON t.teacher_id = te.teacher_id "
        "LEFT JOIN classrooms r ON t.room_id = r.room_id "
        "WHERE t.day = ? AND " + _where + " ORDER BY t.start_time",
        (today,) + _args)
    upcoming = query(
        "SELECT e.exam_date, e.exam_title, s.subject_name FROM exams e "
        "LEFT JOIN subjects s ON e.subject_id = s.subject_id "
        "WHERE e.exam_date >= ? ORDER BY e.exam_date LIMIT 6",
        (date.today().isoformat(),))
    if today_classes:
        rows = "".join(
            "<tr><td>" + c["start_time"] + "–" + c["end_time"] + "</td><td>"
            + c["class_name"] + "</td><td>" + (c["subject_name"] or "")
            + "</td><td>" + (c["teacher_name"] or "") + "</td><td>"
            + (c["room_name"] or "") + "</td></tr>"
            for c in today_classes)
        today_html = ("<table><tr><th>Time</th><th>Class</th><th>Subject</th>"
                      "<th>Teacher</th><th>Room</th></tr>" + rows + "</table>")
    else:
        today_html = ("<p>No classes scheduled for today yet. Add some in "
                      "<a href='/timetable'>Timetable →</a></p>")
    if upcoming:
        upcoming_html = "".join(
            "<p class='row'>• <b>" + e["exam_date"] + "</b> — "
            + (e["subject_name"] or "") + ": "
            + (e["exam_title"] or "") + "</p>" for e in upcoming)
    else:
        upcoming_html = "<p>No evaluations coming up.</p>"
    today_adj = query(
        "SELECT a.start_time, a.end_time, a.class_name, s.subject_name, "
        "t1.teacher_name AS absent_name, t2.teacher_name AS sub_name "
        "FROM adjustments a "
        "LEFT JOIN subjects s ON a.subject_id = s.subject_id "
        "LEFT JOIN teachers t1 ON a.absent_teacher_id = t1.teacher_id "
        "LEFT JOIN teachers t2 ON a.substitute_teacher_id = t2.teacher_id "
        "WHERE a.day = ? ORDER BY a.start_time", (today,))
    if today_adj:
        adj_html = "".join(
            "<p class='row'>• <b>" + r["start_time"] + "–" + r["end_time"]
            + "</b> — " + r["class_name"] + " (" + (r["subject_name"] or "")
            + "): " + (r["absent_name"] or "") + " is absent, <b>"
            + (r["sub_name"] or "") + "</b> covers the class</p>"
            for r in today_adj)
        adj_panel = ("<div class='panel'><h3>🔄 Today's Adjustments — "
                     "Teacher on Leave</h3>" + adj_html
                     + "<p><a href='/leave'>See all adjustments →</a></p>"
                     "</div>")
    else:
        adj_panel = ""
    body = ("<h2>Welcome back 👋</h2>"
            "<p class='subtitle'>Everything in one place — timetables, "
            "clashes, exams, attendance and reports.</p>"
            + stat_cards(page_stats())
            + "<div class='panel'><h3>🗓 Today's Classes — " + today
            + "</h3>" + today_html + "</div>"
            + adj_panel
            + "<div class='panel'><h3>📝 Upcoming Evaluations</h3>"
            + upcoming_html
            + "<p><a href='/exams'>See all evaluations →</a></p></div>"
            + "<div class='panel'><h3>🕐 Faculty Office Hours</h3>"
            + "".join("<p class='row'>• <b>" + day + " " + time + "</b> — "
                      + name + " (" + course + ")</p>"
                      for day, time, name, course in OFFICE_HOURS)
            + "</div>"
            + "<div class='panel'><h3>⚡ Quick Actions</h3>"
            + "<div class='quick-actions'>"
            + "<a href='/teachers'>👩‍🏫 Manage Teachers</a>"
            + "<a href='/timetable'>🗓 View Timetable</a>"
            + "<a href='/attendance'>✅ Manage Attendance</a>"
            + "<a href='/exams'>📝 View Examinations</a>"
            + "<a href='/teachers'>🕐 Check Teacher Free Slots</a>"
            + "</div></div>"
            + "<a class='btn green' href='/seed'>✨ Load my real "
            "timetable</a>"
            + "<a class='btn' href='/timetable'>➕ Add a class</a>"
            + "<a class='btn amber' href='/conflicts'>⚠ Check for "
            "clashes</a>")
    return layout("Dashboard", body)


@app.route("/teachers", methods=["GET", "POST"])
def teachers():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        dept = request.form.get("department", "").strip()
        if name and dept:
            query("INSERT INTO teachers (teacher_name, department) "
                  "VALUES (?, ?)", (name, dept))
            flash("✅ " + name + " added successfully!", "success")
        else:
            flash("⚠ Please fill both name and department.", "error")
        return redirect(url_for("teachers"))
    search = request.args.get("search", "").strip()
    if search:
        rows = query("SELECT * FROM teachers WHERE teacher_name LIKE ? "
                     "OR department LIKE ? ORDER BY teacher_name",
                     ("%" + search + "%", "%" + search + "%"))
    else:
        rows = query("SELECT * FROM teachers ORDER BY teacher_name")
    if rows:
        table_rows = "".join(
            "<tr><td>" + str(i) + "</td><td>"
            + t["teacher_name"] + "</td><td>" + (t["department"] or "")
            + "</td><td><a class='btn' href='/teacher-timetable?teacher_id="
            + str(t["teacher_id"]) + "'>Timetable</a> "
            "<a class='btn red' href='/teachers/delete/"
            + str(t["teacher_id"])
            + "' onclick=\"return confirm('Delete this teacher?')\">"
            "Delete</a></td></tr>" for i, t in enumerate(rows, start=1))
        table = ("<table><tr><th>Sr. No.</th><th>Name</th><th>Department</th>"
                 "<th></th></tr>" + table_rows + "</table>")
    else:
        table = ("<p>No teachers yet — add one above, or use 'Load my real timetable' on the dashboard.</p>")
    body = ("<h2>👩‍🏫 Teacher Management</h2>"
            "<p class='subtitle'>Add, search, view and delete teachers.</p>"
            "<div class='panel'><h3>➕ Add a Teacher</h3>"
            "<form method='post'><label>Teacher Name</label><br>"
            "<input type='text' name='name' placeholder='e.g. Rahul Sharma' "
            "required><label>Department</label><br>"
            "<input type='text' name='department' "
            "placeholder='e.g. Mathematics' required>"
            "<button class='btn green' type='submit'>Add Teacher</button>"
            "</form></div>"
            "<div class='panel'><h3>Registered Teachers</h3>"
            "<form method='get'><input type='text' name='search' "
            "placeholder='🔍 Search by name or department' value='"
            + search + "'>"
            "<button class='btn' type='submit'>Search</button></form>"
            + table + "</div>")
    return layout("Teachers", body)


@app.route("/teachers/delete/<int:teacher_id>")
def delete_teacher(teacher_id):
    query("DELETE FROM teachers WHERE teacher_id = ?", (teacher_id,))
    flash("🗑 Teacher deleted.", "success")
    return redirect(url_for("teachers"))


@app.route("/students", methods=["GET", "POST"])
def students():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        class_name = request.form.get("class_name", "").strip()
        roll_number = request.form.get("roll_number", "").strip()
        if name and class_name:
            query("INSERT INTO students (student_name, class_name, "
                  "roll_number) VALUES (?, ?, ?)",
                  (name, class_name, roll_number))
            flash("✅ " + name + " added successfully!", "success")
        else:
            flash("⚠ Please fill name and class.", "error")
        return redirect(url_for("students"))
    search = request.args.get("search", "").strip()
    if search:
        rows = query("SELECT * FROM students WHERE student_name LIKE ? "
                     "OR class_name LIKE ? OR roll_number LIKE ? "
                     "ORDER BY class_name, student_name",
                     ("%" + search + "%", "%" + search + "%",
                      "%" + search + "%"))
    else:
        rows = query("SELECT * FROM students "
                     "ORDER BY class_name, student_name")
    if rows:
        table_rows = "".join(
            "<tr><td>" + str(i) + "</td><td>"
            + s["student_name"] + "</td><td>" + (s["class_name"] or "")
            + "</td><td>" + (s["roll_number"] or "")
            + "</td><td><a class='btn red' href='/students/delete/"
            + str(s["student_id"])
            + "' onclick=\"return confirm('Delete this student?')\">"
            "Delete</a></td></tr>" for i, s in enumerate(rows, start=1))
        table = ("<table><tr><th>Sr. No.</th><th>Name</th><th>Class</th>"
                 "<th>Roll Number</th><th></th></tr>" + table_rows + "</table>")
    else:
        table = ("<p>No students yet — add one above, or use 'Load my real timetable' on the dashboard.</p>")
    body = ("<h2>🎓 Student Management</h2>"
            "<p class='subtitle'>Add, search, view and delete students.</p>"
            "<div class='panel'><h3>➕ Add a Student</h3>"
            "<form method='post'><label>Student Name</label><br>"
            "<input type='text' name='name' placeholder='e.g. Arjun Singh' "
            "required><label>Class</label><br>"
            "<input type='text' name='class_name' placeholder='e.g. 10th' "
            "required><label>Roll Number</label><br>"
            "<input type='text' name='roll_number' "
            "placeholder='e.g. 2610994010'>"
            "<button class='btn green' type='submit'>Add Student</button>"
            "</form></div>"
            "<div class='panel'><h3>Registered Students</h3>"
            "<form method='get'><input type='text' name='search' "
            "placeholder='🔍 Search by name, class or roll no.' value='"
            + search
            + "'><button class='btn' type='submit'>Search</button></form>"
            + table + "</div>")
    return layout("Students", body)


@app.route("/students/delete/<int:student_id>")
def delete_student(student_id):
    query("DELETE FROM students WHERE student_id = ?", (student_id,))
    flash("🗑 Student deleted.", "success")
    return redirect(url_for("students"))


@app.route("/timetable", methods=["GET", "POST"])
def timetable():
    if request.method == "POST":
        class_name = request.form.get("class_name", "").strip()
        day = request.form.get("day")
        start = request.form.get("start_time")
        end = request.form.get("end_time")
        teacher_id = int(request.form.get("teacher_id") or 0) or None
        subject_id = int(request.form.get("subject_id") or 0) or None
        room_id = int(request.form.get("room_id") or 0) or None
        is_lab = 1 if request.form.get("is_lab") else 0
        if not class_name or not teacher_id or not subject_id or not room_id:
            flash("⚠ Fill the class and pick teacher, subject and room.",
                  "error")
        elif start >= end:
            flash("⚠ End time must be after start time.", "error")
        else:
            clashes = check_timetable_clashes(class_name, day, start, end,
                                              teacher_id, room_id)
            if clashes:
                for clash in clashes:
                    flash("⛔ " + clash, "error")
            else:
                query("INSERT INTO timetable (class_name, day, start_time, "
                      "end_time, teacher_id, subject_id, room_id, is_lab) "
                      "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                      (class_name, day, start, end, teacher_id, subject_id,
                       room_id, is_lab))
                flash("✅ Class added — no clashes!", "success")
        return redirect(url_for("timetable"))
    # Class filter for the saved timetable below: pick one class to see
    # only that class's week. The teachers' other classes are never
    # listed here — they show only on the Teacher Timetable page.
    _where, _args = class_only_clause("t.")
    _where_names, _args_names = class_only_clause()
    class_names = [r["class_name"] for r in query(
        "SELECT DISTINCT class_name FROM timetable WHERE " + _where_names
        + " ORDER BY class_name", _args_names)]
    chosen_class = request.args.get("class_name", "")
    where = _where
    params = list(_args)
    if chosen_class:
        where += " AND t.class_name = ?"
        params.append(chosen_class)
    rows = query(
        "SELECT t.timetable_id, t.class_name, t.day, t.start_time, "
        "t.end_time, t.is_lab, te.teacher_name, s.subject_name, "
        "r.room_name "
        "FROM timetable t "
        "LEFT JOIN teachers te ON t.teacher_id = te.teacher_id "
        "LEFT JOIN subjects s ON t.subject_id = s.subject_id "
        "LEFT JOIN classrooms r ON t.room_id = r.room_id "
        "WHERE " + where, params)
    # Monday first, not alphabetical (Friday would come before Monday).
    rows.sort(key=lambda e: (DAYS.index(e["day"]) if e["day"] in DAYS
                             else 99, e["start_time"]))
    teachers = query("SELECT * FROM teachers ORDER BY teacher_name")
    subjects = query("SELECT * FROM subjects ORDER BY subject_name")
    rooms = query("SELECT * FROM classrooms ORDER BY room_name")
    day_opts = "".join("<option>" + d + "</option>" for d in DAYS)
    start_opts = "".join("<option>" + p + "</option>" for p in PERIODS)
    end_opts = "".join("<option>" + p + "</option>" for p in
                       ["10:00", "11:00", "12:00", "13:00", "14:00", "15:00",
                        "16:00"])
    teacher_opts = options(teachers, "teacher_id", "teacher_name")
    subject_opts = "".join(
        "<option value='" + str(s["subject_id"]) + "'>"
        + s["subject_name"] + " (" + (s["subject_code"] or "") + ")</option>"
        for s in subjects)
    room_opts = options(rooms, "room_id", "room_name")
    if rows:
        table_rows = "".join(
            "<tr><td>" + e["class_name"] + "</td><td>" + e["day"]
            + "</td><td>" + e["start_time"] + "–" + e["end_time"]
            + "</td><td>" + subject_label(e) + "</td><td>"
            + (e["teacher_name"] or "") + "</td><td>"
            + (e["room_name"] or "")
            + "</td><td><a class='btn red' href='/timetable/delete/"
            + str(e["timetable_id"])
            + "' onclick=\"return confirm('Delete this class?')\">"
            "Delete</a></td></tr>" for e in rows)
        table = ("<table><tr><th>Class</th><th>Day</th><th>Time</th>"
                 "<th>Subject</th><th>Teacher</th><th>Room</th><th></th></tr>"
                 + table_rows + "</table>")
    else:
        table = "<p>No classes saved yet.</p>"
    warn = ""
    if not teachers:
        warn = ("<p class='bad'>⚠ Add teachers first (Teachers page), and "
                "subjects/rooms via 'Load my real timetable' on the dashboard.</p>")
    free_html = ""
    free_slots = request.args.get("show_free")
    if free_slots:
        teacher_id = request.args.get("teacher_id", type=int)
        day = request.args.get("day", "Monday")
        teacher = query("SELECT * FROM teachers WHERE teacher_id = ?",
                        (teacher_id,), one=True) if teacher_id else None
        slots = find_free_slots(teacher_id, day) if teacher_id else []
        if teacher:
            if slots:
                free_html = ("<p style='margin-top:10px;'>Free slots for <b>"
                             + teacher["teacher_name"] + "</b> on <b>" + day
                             + "</b>: <span class='ok'>" + ", ".join(slots)
                             + "</span></p>")
            else:
                free_html = ("<p class='bad'>No free slot left on this "
                             "day.</p>")
    class_opts = "".join(
        "<option" + (" selected" if c == chosen_class else "") + ">"
        + c + "</option>" for c in class_names)
    filter_html = ""
    if class_names:
        filter_html = ("<form method='get' action='/timetable' "
                       "style='margin-bottom:10px;'><label>Class timetable "
                       "for</label> <select name='class_name'>" + class_opts
                       + "</select> <button class='btn' type='submit'>Show"
                       "</button> <a href='/timetable'>Show all</a></form>")
    body = ("<h2>🗓 Timetable Management</h2>"
            "<p class='subtitle'>Add classes — clashes are checked "
            "automatically before saving.</p>"
            "<div class='panel'><h3>➕ Add a Class</h3>"
            "<form method='post'><label>Class</label><br>"
            "<input type='text' name='class_name' placeholder='e.g. 10th' "
            "required><label>Day</label>"
            "<select name='day'>" + day_opts + "</select>"
            "<label>Start</label>"
            "<select name='start_time'>" + start_opts + "</select>"
            "<label>End</label>"
            "<select name='end_time'>" + end_opts + "</select><br>"
            "<label>Teacher</label>"
            "<select name='teacher_id'>" + teacher_opts + "</select>"
            "<label>Subject</label>"
            "<select name='subject_id'>" + subject_opts + "</select>"
            "<label>Room</label>"
            "<select name='room_id'>" + room_opts + "</select><br>"
            "<label><input type='checkbox' name='is_lab' value='1'> "
            "Lab session (L)</label><br>"
            "<button class='btn green' type='submit'>Add Class</button>"
            "</form>" + warn + "</div>"
            "<div class='panel'><h3>🕐 Find Free Slots</h3>"
            "<form method='get' action='/timetable'>"
            "<input type='hidden' name='show_free' value='1'>"
            "<label>Teacher</label>"
            "<select name='teacher_id'>" + teacher_opts + "</select>"
            "<label>Day</label>"
            "<select name='day'>" + day_opts + "</select>"
            "<button class='btn amber' type='submit'>Show Free Slots"
            "</button></form>" + free_html + "</div>"
            "<div class='panel'><h3>Saved Timetable"
            + (" — " + chosen_class if chosen_class else "")
            + "</h3>" + filter_html + table
            + "</div>")
    # Weekly grid for the class — days across, periods down, like the
    # printed timetable sheet. Defaults to the first class saved.
    grid_class = chosen_class or (class_names[0] if class_names else "")
    grid_html = ""
    if grid_class:
        grid_rows = [e for e in rows if e["class_name"] == grid_class] \
            if chosen_class else query(
                "SELECT t.class_name, t.day, t.start_time, t.end_time, "
                "t.is_lab, te.teacher_name, s.subject_name, r.room_name "
                "FROM timetable t "
                "LEFT JOIN teachers te ON t.teacher_id = te.teacher_id "
                "LEFT JOIN subjects s ON t.subject_id = s.subject_id "
                "LEFT JOIN classrooms r ON t.room_id = r.room_id "
                "WHERE t.class_name = ?", (grid_class,))
        grid_html = ("<div class='panel'><h3>📅 Weekly Grid — "
                     + grid_class + "</h3>"
                     + week_grid(grid_rows, lambda e:
                                 "<b>" + subject_label(e) + "</b><br>"
                                 "<small>" + (e["teacher_name"] or "")
                                 + "</small>")
                     + "</div>")
    body = body + grid_html
    return layout("Timetable", body)


@app.route("/teacher-timetable")
def teacher_timetable():
    """One teacher's own timetable — separate from the class timetable.
    Pick a teacher and see only their classes, day by day."""
    teachers = query("SELECT * FROM teachers ORDER BY teacher_name")
    teacher_id = request.args.get("teacher_id", type=int)
    teacher = None
    if teacher_id:
        teacher = query("SELECT * FROM teachers WHERE teacher_id = ?",
                        (teacher_id,), one=True)
    teacher_opts = "".join(
        "<option value='" + str(t["teacher_id"]) + "'"
        + (" selected" if teacher and t["teacher_id"] == teacher_id else "")
        + ">" + t["teacher_name"] + " (" + (t["department"] or "")
        + ")</option>" for t in teachers)
    result = ""
    if teacher:
        rows = query(
            "SELECT t.class_name, t.day, t.start_time, t.end_time, "
            "t.is_lab, s.subject_name, r.room_name FROM timetable t "
            "LEFT JOIN subjects s ON t.subject_id = s.subject_id "
            "LEFT JOIN classrooms r ON t.room_id = r.room_id "
            "WHERE t.teacher_id = ?", (teacher_id,))
        rows.sort(key=lambda e: (DAYS.index(e["day"]) if e["day"] in DAYS
                                 else 99, e["start_time"]))
        # Weekly grid — this teacher's week, days across, periods down.
        grid = week_grid(rows, lambda e:
                         "<b>" + subject_label(e) + "</b><br><small>"
                         + e["class_name"] + " · " + (e["room_name"] or "")
                         + "</small>")
        result = ("<div class='panel'><h3>📅 "
                  + teacher["teacher_name"] + " — "
                  + str(len(rows)) + " classes this week</h3>"
                  + grid + "</div>")
        # Full table too: teacher name, subject, day, time, class, room.
        table_rows = "".join(
            "<tr><td>" + str(i) + "</td><td>"
            + teacher["teacher_name"] + "</td><td>"
            + subject_label(e) + "</td><td>" + e["day"]
            + "</td><td>" + e["start_time"] + "–" + e["end_time"]
            + "</td><td>" + e["class_name"] + "</td><td>"
            + (e["room_name"] or "") + "</td></tr>"
            for i, e in enumerate(rows, start=1))
        result += ("<div class='panel'><h3>📋 Full Timetable — "
                   + teacher["teacher_name"] + "</h3><table><tr>"
                   "<th>Sr. No.</th><th>Teacher Name</th><th>Subject</th>"
                   "<th>Day</th><th>Time</th><th>Class</th><th>Room</th>"
                   "</tr>" + table_rows + "</table></div>")
    elif teacher_id:
        result = "<p class='bad'>That teacher was not found.</p>"
    body = ("<h2>👩‍🏫 Teacher Timetable</h2>"
            "<p class='subtitle'>Each teacher's own timetable — separate "
            "from the class timetable. Pick a teacher to see their week.</p>"
            "<div class='panel'><form method='get' "
            "action='/teacher-timetable'><label>Teacher</label> "
            "<select name='teacher_id'>" + teacher_opts + "</select> "
            "<button class='btn green' type='submit'>Show Timetable"
            "</button></form></div>" + result)
    return layout("Teacher Timetable", body)


@app.route("/timetable/delete/<int:tt_id>")
def delete_timetable(tt_id):
    query("DELETE FROM timetable WHERE timetable_id = ?", (tt_id,))
    flash("🗑 Class deleted.", "success")
    return redirect(url_for("timetable"))


@app.route("/conflicts")
def conflicts():
    _where, _args = class_only_clause("t.")
    rows = query(
        "SELECT t.class_name, t.day, t.start_time, t.end_time, "
        "t.teacher_id, t.room_id, te.teacher_name, r.room_name "
        "FROM timetable t "
        "LEFT JOIN teachers te ON t.teacher_id = te.teacher_id "
        "LEFT JOIN classrooms r ON t.room_id = r.room_id "
        "WHERE " + _where, _args)
    problems = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            if a["day"] != b["day"]:
                continue
            if not overlaps(a["start_time"], a["end_time"],
                            b["start_time"], b["end_time"]):
                continue
            when = a["day"] + " " + a["start_time"] + "–" + a["end_time"]
            if a["teacher_id"] and a["teacher_id"] == b["teacher_id"]:
                problems.append(
                    "Teacher clash — " + a["teacher_name"] + " teaches "
                    + a["class_name"] + " and " + b["class_name"]
                    + " at the same time (" + when + ")")
            if a["room_id"] and a["room_id"] == b["room_id"]:
                problems.append(
                    "Room clash — " + (a["room_name"] or "Room")
                    + " is booked for " + a["class_name"] + " and "
                    + b["class_name"] + " at the same time (" + when + ")")
            if a["class_name"] == b["class_name"]:
                problems.append(
                    "Class clash — " + a["class_name"]
                    + " has two classes at once (" + when + ")")
    if not problems:
        inner = ("<p class='ok' style='font-size:18px;'>✅ No clashes "
                 "found!<br>Your timetable is clean.</p>")
    else:
        inner = ("<h3 class='bad'>⛔ " + str(len(problems))
                 + " clash(es) found:</h3>"
                 + "".join("<p class='row'>• " + p + "</p>"
                           for p in problems)
                 + "<p>Fix them in <a href='/timetable'>Timetable →</a> by "
                   "deleting or moving one of the clashing classes.</p>")
    body = ("<h2>⚠ Conflict Detection</h2>"
            "<p class='subtitle'>Every teacher, room and class clash in the "
            "saved timetable.</p>"
            "<div class='panel'>" + inner + "</div>")
    return layout("Conflict Detection", body)


@app.route("/leave", methods=["GET", "POST"])
def leave():
    """Teacher leave & substitute adjustment.
    Pick the absent teacher and the day — the app looks at every other
    teacher's timetable and suggests a free substitute for each class.
    Same-subject teachers are suggested first; if none is free, any
    free teacher is suggested instead. Inside each group the teacher
    with the most free lectures that day is picked automatically, so
    the user only has to press Save. Saving only records the
    adjustment for that day — the real timetable does not change."""
    if request.args.get("delete"):
        query("DELETE FROM adjustments WHERE adjustment_id = ?",
              (request.args.get("delete"),))
        flash("✅ Adjustment deleted.", "success")
        return redirect(url_for("leave"))
    teachers = query("SELECT * FROM teachers ORDER BY teacher_name")
    # --- Save the chosen substitutes ---
    if request.method == "POST" and request.form.get("action") == "save":
        absent_id = int(request.form.get("teacher_id"))
        day = request.form.get("day")
        leave_date = request.form.get("leave_date", "").strip() or None
        n = int(request.form.get("n_classes", "0"))
        saved = 0
        for i in range(n):
            sub = request.form.get("sub_" + str(i), "").strip()
            if not sub:
                continue
            query("INSERT INTO adjustments (day, leave_date, class_name, "
                  "subject_id, start_time, end_time, absent_teacher_id, "
                  "substitute_teacher_id, room_id) "
                  "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                  (day, leave_date, request.form.get("cls_" + str(i)),
                   int(request.form.get("subj_" + str(i))),
                   request.form.get("start_" + str(i)),
                   request.form.get("end_" + str(i)), absent_id,
                   int(sub), int(request.form.get("room_" + str(i)))))
            saved += 1
        if saved:
            flash("✅ " + str(saved) + " adjustment(s) saved for "
                  + day + ".", "success")
        else:
            flash("⚠ No substitute was picked — nothing saved.", "error")
        return redirect(url_for("leave"))
    # --- Find substitutes for the absent teacher's classes that day ---
    suggest_html = ""
    if request.method == "POST" and request.form.get("action") == "find":
        absent_id = int(request.form.get("teacher_id"))
        day = request.form.get("day")
        leave_date = request.form.get("leave_date", "").strip()
        absent = query("SELECT * FROM teachers WHERE teacher_id = ?",
                       (absent_id,), one=True)
        classes = query(
            "SELECT t.*, s.subject_name, r.room_name FROM timetable t "
            "LEFT JOIN subjects s ON t.subject_id = s.subject_id "
            "LEFT JOIN classrooms r ON t.room_id = r.room_id "
            "WHERE t.teacher_id = ? AND t.day = ? ORDER BY t.start_time",
            (absent_id, day))
        if not classes:
            suggest_html = ("<div class='panel'><p>✅ " + absent["teacher_name"]
                            + " has no class on " + day
                            + " — nothing to adjust.</p></div>")
        else:
            rows_html = ""
            for i, c in enumerate(classes):
                same, others = find_substitutes(
                    absent_id, day, c["start_time"], c["end_time"],
                    c["subject_id"])
                if same:
                    note = "✅ Same subject"
                    options = ([(t, True) for t in same]
                               + [(t, False) for t in others])
                elif others:
                    note = ("⚠ No same-subject teacher is free — "
                            "auto-picked most-free teacher")
                    options = [(t, False) for t in others]
                else:
                    note = "⛔ No teacher is free at this time"
                    options = []
                opts = ""
                for k, (t, is_same) in enumerate(options):
                    n_free = len(find_free_slots(t["teacher_id"], day))
                    label = t["teacher_name"]
                    if is_same:
                        label += (" (same subject, " + str(n_free)
                                  + " free today)")
                    else:
                        label += " (" + str(n_free) + " free today)"
                    opts += ("<option value='" + str(t["teacher_id"]) + "'"
                             + (" selected" if k == 0 else "") + ">"
                             + label + "</option>")
                if not opts:
                    opts = "<option value=''>— No substitute —</option>"
                rows_html += (
                    "<tr><td>" + c["start_time"] + "–" + c["end_time"]
                    + "</td><td>" + c["class_name"] + "</td><td>"
                    + (c["subject_name"] or "") + "</td><td>" + note
                    + "</td><td><select name='sub_" + str(i) + "'>" + opts
                    + "</select>"
                    + "<input type='hidden' name='cls_" + str(i)
                    + "' value='" + c["class_name"] + "'>"
                    + "<input type='hidden' name='subj_" + str(i)
                    + "' value='" + str(c["subject_id"]) + "'>"
                    + "<input type='hidden' name='start_" + str(i)
                    + "' value='" + c["start_time"] + "'>"
                    + "<input type='hidden' name='end_" + str(i)
                    + "' value='" + c["end_time"] + "'>"
                    + "<input type='hidden' name='room_" + str(i)
                    + "' value='" + str(c["room_id"]) + "'>"
                    + "</td></tr>")
            suggest_html = (
                "<div class='panel'><h3>🔄 Suggested adjustments — "
                + absent["teacher_name"] + " (" + day
                + (", " + leave_date if leave_date else "") + ")</h3>"
                "<p class='subtitle'>The free teacher with the most free "
                "lectures that day is picked automatically (same-subject "
                "teachers first). You can change any substitute before "
                "saving.</p>"
                "<form method='post'><input type='hidden' name='action' "
                "value='save'>"
                "<input type='hidden' name='teacher_id' value='"
                + str(absent_id) + "'>"
                "<input type='hidden' name='day' value='" + day + "'>"
                "<input type='hidden' name='leave_date' value='"
                + leave_date + "'>"
                "<input type='hidden' name='n_classes' value='"
                + str(len(classes)) + "'>"
                "<table><tr><th>Time</th><th>Class</th><th>Subject</th>"
                "<th>Substitute</th><th>Pick substitute</th></tr>"
                + rows_html + "</table>"
                "<button class='btn green' type='submit'>💾 Save "
                "adjustments</button></form></div>")
    # --- Saved adjustments ---
    saved_rows = query(
        "SELECT a.*, s.subject_name, "
        "t1.teacher_name AS absent_name, t2.teacher_name AS sub_name, "
        "r.room_name FROM adjustments a "
        "LEFT JOIN subjects s ON a.subject_id = s.subject_id "
        "LEFT JOIN teachers t1 ON a.absent_teacher_id = t1.teacher_id "
        "LEFT JOIN teachers t2 ON a.substitute_teacher_id = t2.teacher_id "
        "LEFT JOIN classrooms r ON a.room_id = r.room_id "
        "ORDER BY a.day, a.start_time")
    if saved_rows:
        saved_html = "".join(
            "<tr><td>" + r["day"]
            + (", " + r["leave_date"] if r["leave_date"] else "")
            + "</td><td>" + r["start_time"] + "–" + r["end_time"]
            + "</td><td>" + r["class_name"] + "</td><td>"
            + (r["subject_name"] or "") + "</td><td>"
            + (r["absent_name"] or "") + "</td><td><b>"
            + (r["sub_name"] or "") + "</b></td><td>"
            + (r["room_name"] or "") + "</td><td><a class='btn red' href='/leave?delete="
            + str(r["adjustment_id"])
            + "' onclick=\"return confirm('Delete this adjustment?')\">"
            "Delete</a></td></tr>" for r in saved_rows)
        saved_html = ("<div class='panel'><h3>💾 Saved adjustments</h3>"
                      "<table><tr><th>Day</th><th>Time</th><th>Class</th>"
                      "<th>Subject</th><th>Absent teacher</th>"
                      "<th>Substitute</th><th>Room</th><th></th></tr>"
                      + saved_html + "</table></div>")
    else:
        saved_html = ""
    teacher_opts = "".join(
        "<option value='" + str(t["teacher_id"]) + "'>"
        + t["teacher_name"] + "</option>" for t in teachers)
    day_opts = "".join("<option>" + d + "</option>" for d in WEEK_DAYS)
    body = ("<h2>🔄 Teacher Leave &amp; Adjustment</h2>"
            "<p class='subtitle'>A teacher is absent or on leave? Pick the "
            "teacher and the day — the app looks at every other teacher's "
            "timetable and suggests a free substitute for each class. "
            "The adjustment is for one day only: the real timetable does "
            "not change, this only records who covers which class.</p>"
            "<div class='panel'><h3>➕ New leave</h3>"
            "<form method='post'><input type='hidden' name='action' "
            "value='find'>"
            "<label>Absent teacher</label><br><select name='teacher_id'>"
            + teacher_opts + "</select><br><br>"
            "<label>Day</label><br><select name='day'>" + day_opts
            + "</select><br><br>"
            "<label>Date (optional)</label><br>"
            "<input type='date' name='leave_date'><br><br>"
            "<button class='btn green' type='submit'>🔍 Find "
            "substitutes</button></form></div>"
            + suggest_html + saved_html)
    return layout("Leave & Adjustment", body)


@app.route("/exams", methods=["GET", "POST"])
def exams():
    if request.method == "POST":
        class_name = request.form.get("class_name", "").strip()
        exam_date = request.form.get("exam_date", "").strip()
        start = request.form.get("start_time")
        end = request.form.get("end_time")
        subject_id = int(request.form.get("subject_id") or 0) or None
        room_id = int(request.form.get("room_id") or 0) or None
        invig_id = int(request.form.get("invigilator_id") or 0) or None
        if not class_name or not subject_id or not room_id or not invig_id:
            flash("⚠ Fill every field before adding the exam.", "error")
        elif start >= end:
            flash("⚠ End time must be after start time.", "error")
        else:
            clashes = []
            rows = query(
                "SELECT e.class_name, e.start_time, e.end_time, "
                "e.room_id, e.invigilator_id, r.room_name, "
                "te.teacher_name FROM exams e "
                "LEFT JOIN classrooms r ON e.room_id = r.room_id "
                "LEFT JOIN teachers te ON e.invigilator_id = te.teacher_id "
                "WHERE e.exam_date = ?", (exam_date,))
            for row in rows:
                if not overlaps(start, end, row["start_time"],
                                row["end_time"]):
                    continue
                if room_id and row["room_id"] == room_id:
                    clashes.append(
                        "Room clash: " + (row["room_name"] or "Room")
                        + " is already used for " + row["class_name"]
                        + " at " + row["start_time"] + "–"
                        + row["end_time"])
                if invig_id and row["invigilator_id"] == invig_id:
                    clashes.append(
                        "Invigilator clash: " + row["teacher_name"]
                        + " already has duty for " + row["class_name"]
                        + " at " + row["start_time"] + "–"
                        + row["end_time"])
            if clashes:
                for clash in clashes:
                    flash("⛔ " + clash, "error")
            else:
                exam_title = request.form.get("exam_title", "").strip()
                query("INSERT INTO exams (subject_id, class_name, exam_date,"
                      " start_time, end_time, room_id, invigilator_id, "
                      "exam_title) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                      (subject_id, class_name, exam_date, start, end,
                       room_id, invig_id, exam_title or None))
                flash("✅ Exam scheduled — no clashes!", "success")
        return redirect(url_for("exams"))
    rows = query(
        "SELECT e.exam_id, e.class_name, e.exam_date, e.start_time, "
        "e.end_time, e.exam_title, s.subject_name, r.room_name, "
        "te.teacher_name "
        "FROM exams e "
        "LEFT JOIN subjects s ON e.subject_id = s.subject_id "
        "LEFT JOIN classrooms r ON e.room_id = r.room_id "
        "LEFT JOIN teachers te ON e.invigilator_id = te.teacher_id "
        "ORDER BY e.exam_date, e.start_time")
    subjects = query("SELECT * FROM subjects ORDER BY subject_name")
    rooms = query("SELECT * FROM classrooms ORDER BY room_name")
    teachers = query("SELECT * FROM teachers ORDER BY teacher_name")
    start_opts = "".join("<option>" + p + "</option>" for p in
                         ["09:00", "10:00", "11:00", "13:00", "14:00"])
    end_opts = "".join("<option>" + p + "</option>" for p in
                       ["10:00", "11:00", "12:00", "14:00", "15:00", "16:00"])
    if rows:
        table_rows = "".join(
            "<tr><td>" + e["exam_date"] + "</td><td>"
            + (e["exam_title"] or "") + "</td><td>" + e["class_name"]
            + "</td><td>" + (e["subject_name"] or "") + "</td><td>"
            + e["start_time"] + "–" + e["end_time"]
            + "</td><td>" + (e["room_name"] or "") + "</td><td>"
            + (e["teacher_name"] or "")
            + "</td><td><a class='btn red' href='/exams/delete/"
            + str(e["exam_id"])
            + "' onclick=\"return confirm('Delete this exam?')\">"
            "Delete</a></td></tr>" for e in rows)
        table = ("<table><tr><th>Date</th><th>Title</th><th>Class</th>"
                 "<th>Subject</th><th>Time</th><th>Room</th>"
                 "<th>Invigilator</th><th></th></tr>"
                 + table_rows + "</table>")
    else:
        table = "<p>No exams scheduled yet.</p>"
    body = ("<h2>📝 Examination Management</h2>"
            "<p class='subtitle'>Exam dates, rooms and invigilator duties "
            "— clash-checked.</p>"
            "<div class='panel'><h3>➕ Schedule an Exam</h3>"
            "<form method='post'><label>Title</label><br>"
            "<input type='text' name='exam_title' "
            "placeholder='e.g. CE-4, Final Project, End term exam'>"
            "<label>Class</label><br>"
            "<input type='text' name='class_name' placeholder='e.g. 10th' "
            "required><label>Exam Date</label>"
            "<input type='date' name='exam_date' value='2026-12-10' required>"
            "<label>Start</label><select name='start_time'>" + start_opts
            + "</select><label>End</label><select name='end_time'>"
            + end_opts + "</select><br>"
            "<label>Subject</label><select name='subject_id'>"
            + "".join("<option value='" + str(s["subject_id"]) + "'>"
                      + s["subject_name"] + " ("
                      + (s["subject_code"] or "") + ")</option>"
                      for s in subjects) + "</select>"
            "<label>Room</label><select name='room_id'>"
            + options(rooms, "room_id", "room_name") + "</select>"
            "<label>Invigilator (Teacher)</label>"
            "<select name='invigilator_id'>"
            + options(teachers, "teacher_id", "teacher_name") + "</select>"
            "<br><button class='btn green' type='submit'>Schedule Exam"
            "</button></form></div>"
            "<div class='panel'><h3>Scheduled Exams</h3>" + table + "</div>")
    return layout("Examinations", body)


@app.route("/exams/delete/<int:exam_id>")
def delete_exam(exam_id):
    query("DELETE FROM exams WHERE exam_id = ?", (exam_id,))
    flash("🗑 Exam deleted.", "success")
    return redirect(url_for("exams"))


@app.route("/attendance", methods=["GET", "POST"])
def attendance_page():
    class_name = request.args.get("class_name", "10th")
    att_date = request.args.get("date", date.today().isoformat())
    subject_id = request.args.get("subject_id", type=int)
    if request.method == "POST":
        subject_id = int(request.form.get("subject_id") or 0)
        att_date = request.form.get("date")
        class_name = request.form.get("class_name")
        for key, value in request.form.items():
            if key.startswith("student_"):
                sid = int(key.replace("student_", ""))
                status = "Present" if value == "present" else "Absent"
                query("DELETE FROM attendance WHERE student_id = ? "
                      "AND subject_id = ? AND att_date = ?",
                      (sid, subject_id, att_date))
                query("INSERT INTO attendance (student_id, subject_id, "
                      "class_name, att_date, status) VALUES (?, ?, ?, ?, ?)",
                      (sid, subject_id, class_name, att_date, status))
        flash("✅ Attendance saved!", "success")
        return redirect(url_for("attendance_page", class_name=class_name,
                                date=att_date, subject_id=subject_id))
    students = query("SELECT * FROM students WHERE class_name = ? "
                     "ORDER BY student_name", (class_name,))
    subjects = query("SELECT * FROM subjects ORDER BY subject_name")
    if subject_id is None and subjects:
        subject_id = subjects[0]["subject_id"]  # default: first subject
    subject_opts = ""
    for s in subjects:
        selected = (" selected" if subject_id == s["subject_id"] else "")
        subject_opts += ("<option value='" + str(s["subject_id"]) + "'"
                         + selected + ">" + s["subject_name"] + "</option>")
    if students:
        rows_html = ""
        low = []
        for s in students:
            pct = attendance_percent(s["student_id"])
            pct_text = (str(pct) + "%") if pct is not None else "—"
            if pct is not None and pct < 75:
                low.append(s["student_name"] + " (" + str(pct) + "%)")
            rows_html += ("<tr><td>" + s["student_name"] + "</td><td>"
                          + pct_text + "</td><td><input type='checkbox' "
                          "name='student_" + str(s["student_id"])
                          + "' value='present' checked> Present</td></tr>")
        low_html = ""
        if low:
            low_html = ("<p class='bad' style='margin-top:12px;'>⚠ Low "
                        "attendance (below 75%): " + ", ".join(low) + "</p>")
        table = ("<form method='post'>"
                 "<input type='hidden' name='class_name' value='"
                 + class_name + "'>"
                 "<input type='hidden' name='date' value='" + att_date + "'>"
                 "<input type='hidden' name='subject_id' value='"
                 + str(subject_id or "") + "'>"
                 "<table><tr><th>Student</th><th>Attendance so far</th>"
                 "<th>Present?</th></tr>" + rows_html + "</table>"
                 "<button class='btn green' type='submit'>💾 Save "
                 "Attendance</button></form>" + low_html)
    else:
        table = ("<p>No students found in class " + class_name + ". Add "
                 "them in Students first, or use 'Load my real timetable' on the "
                 "dashboard.</p>")
    body = ("<h2>✅ Attendance Management</h2>"
            "<p class='subtitle'>Tick Present, save, and see each "
            "student's percentage instantly.</p>"
            "<div class='panel'><form method='get'>"
            "<label>Class</label>"
            "<input type='text' name='class_name' value='" + class_name
            + "'><label>Date</label>"
            "<input type='date' name='date' value='" + att_date + "'>"
            "<label>Subject</label><select name='subject_id'>"
            + subject_opts + "</select>"
            "<button class='btn' type='submit'>Load Students</button>"
            "</form></div>"
            "<div class='panel'><h3>Students — tick who is Present</h3>"
            + table + "</div>")
    return layout("Attendance", body)


@app.route("/reports")
def reports_page():
    # Teacher workload and classroom use count only our class
    # timetable — the teachers' other classes show only on the
    # Teacher Timetable page.
    _where, _args = class_only_clause("t.")
    workload = query(
        "SELECT te.teacher_id, te.teacher_name, "
        "COUNT(t.timetable_id) AS n "
        "FROM teachers te LEFT JOIN timetable t "
        "ON t.teacher_id = te.teacher_id AND " + _where +
        " GROUP BY te.teacher_id "
        "ORDER BY n DESC", _args)
    room_use = query(
        "SELECT r.room_name, COUNT(t.timetable_id) AS n "
        "FROM classrooms r LEFT JOIN timetable t "
        "ON t.room_id = r.room_id AND " + _where +
        " GROUP BY r.room_id ORDER BY n DESC", _args)
    students = query("SELECT student_id, student_name FROM students")
    low = []
    for s in students:
        pct = attendance_percent(s["student_id"])
        if pct is not None and pct < 75:
            low.append(s["student_name"] + ": " + str(pct) + "%")
    if low:
        low_html = "".join("<p class='row bad'>• " + item + "</p>"
                           for item in low)
    else:
        low_html = ("<p class='ok'>✅ No student is below 75% right "
                    "now.</p>")
    if workload:
        workload_rows = "".join(
            "<tr><td>" + w["teacher_name"] + "</td><td>" + str(w["n"])
            + "</td><td><a class='btn' href='/teacher-timetable?"
            "teacher_id=" + str(w["teacher_id"]) + "'>Timetable</a>"
            "</td></tr>" for w in workload)
        workload_html = ("<table><tr><th>Teacher</th>"
                         "<th>Classes per week</th><th>Timetable</th></tr>"
                         + workload_rows + "</table>")
    else:
        workload_html = "<p>No teachers yet.</p>"
    body = ("<h2>📊 Reports &amp; Analytics</h2>"
            "<p class='subtitle'>Weekly &amp; monthly overview.</p>"
            + stat_cards(page_stats())
            + "<div class='panel'><h3>👩‍🏫 Teacher Workload "
              "(classes per week)</h3>"
            + workload_html
            + "</div>"
            + "<div class='panel'><h3>🏫 Classroom Use "
              "(classes per week)</h3>"
            + "".join("<p class='row'>• " + r["room_name"] + ": "
                      + str(r["n"]) + " class(es)</p>" for r in room_use
                      if r["n"])
            + "</div>"
            + "<div class='panel'><h3>⚠ Low Attendance (below 75%)</h3>"
            + low_html + "</div>")
    return layout("Reports", body)


@app.route("/seed")
def seed():
    """Load the REAL data (teachers, subjects, rooms, timetable, exams).
    Each part loads only if it is empty, so clicking twice never
    duplicates anything — and if you loaded the older version before,
    clicking again now adds only the missing parts (the teachers'
    other classes)."""
    loaded = []
    # FM-1 was removed from the project — delete it (and its exams)
    # from databases that loaded the older version.
    query("DELETE FROM exams WHERE subject_id IN "
          "(SELECT subject_id FROM subjects WHERE subject_name = 'FM-1')")
    query("DELETE FROM subjects WHERE subject_name = 'FM-1'")
    if count("teachers") == 0:
        for name, dept in REAL_TEACHERS:
            query("INSERT INTO teachers (teacher_name, department) "
                  "VALUES (?, ?)", (name, dept))
        loaded.append("5 teachers")
    if count("subjects") == 0:
        for name, code in REAL_SUBJECTS:
            query("INSERT INTO subjects (subject_name, subject_code) "
                  "VALUES (?, ?)", (name, code))
        loaded.append("16 subjects (6 for our class)")
    else:
        # Older version had fewer subjects — add any that are missing.
        for name, code in [("ASU", "ASU"), ("FYC I", "FYC I"),
                           ("TSS", "TSS"), ("BPT", "BPT"),
                           ("Chemistry & Society", "Chemistry & Society"),
                           ("EVS (Global)", "EVS (Global)"),
                           ("FEE-II", "FEE-II"), ("OOPS-I", "OOPS-I"),
                           ("DBMS", "DBMS"), ("CE I", "CE I")]:
            row = query("SELECT * FROM subjects WHERE subject_name = ?",
                        (name,), one=True)
            if not row:
                query("INSERT INTO subjects (subject_name, subject_code) "
                      "VALUES (?, ?)", (name, code))
                loaded.append(name + " subject")
    if count("classrooms") == 0:
        for name, cap in REAL_ROOMS:
            query("INSERT INTO classrooms (room_name, capacity) "
                  "VALUES (?, ?)", (name, cap))
        loaded.append("12 rooms (2 for our class)")
    else:
        # Older version had fewer rooms — add any that are missing.
        for name, cap in [("PB 708", 60), ("Not specified", 0),
                          ("Escof305", 0), ("Escof302", 0),
                          ("Escof406", 0), ("TG004A", 0),
                          ("Not specified (Pooja Mam)", 0),
                          ("TG-103", 0), ("TG-210", 0),
                          ("LH 304", 0)]:
            row = query("SELECT * FROM classrooms WHERE room_name = ?",
                        (name,), one=True)
            if not row:
                query("INSERT INTO classrooms (room_name, capacity) "
                      "VALUES (?, ?)", (name, cap))
                loaded.append(name + " room")
    teachers = {t["teacher_name"]: t["teacher_id"]
                for t in query("SELECT * FROM teachers")}
    subjects = {s["subject_name"]: s["subject_id"]
                for s in query("SELECT * FROM subjects")}
    rooms = {r["room_name"]: r["room_id"]
             for r in query("SELECT * FROM classrooms")}
    if count("timetable") == 0:
        for cls, day, start, end, teacher, subject, room, is_lab \
                in REAL_TIMETABLE:
            query("INSERT INTO timetable (class_name, day, start_time, "
                  "end_time, teacher_id, subject_id, room_id, is_lab) "
                  "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                  (cls, day, start, end, teachers[teacher],
                   subjects[subject], rooms[room], 1 if is_lab else 0))
        loaded.append("28 classes")
    # The teachers' other classes — see REAL_EXTRA_TIMETABLE,
    # REAL_EXTRA_TIMETABLE_SHIVANI, REAL_EXTRA_TIMETABLE_POOJA,
    # REAL_EXTRA_TIMETABLE_PREETI and REAL_EXTRA_TIMETABLE_MADHU
    # above. These are added whenever they
    # are missing, so they also load on a database that already has
    # the 28 B.E. CE Sem-1 classes, and clicking Load twice never
    # duplicates them.
    for extra_list, who in [
            (REAL_EXTRA_TIMETABLE, "Priya mam's"),
            (REAL_EXTRA_TIMETABLE_SHIVANI, "Shivani mam's"),
            (REAL_EXTRA_TIMETABLE_POOJA, "Pooja mam's"),
            (REAL_EXTRA_TIMETABLE_PREETI, "Preeti mam's"),
            (REAL_EXTRA_TIMETABLE_MADHU, "Madhu mam's")]:
        added_extra = 0
        for cls, day, start, end, teacher, subject, room, is_lab \
                in extra_list:
            exists = query("SELECT * FROM timetable WHERE teacher_id = ? "
                           "AND day = ? AND start_time = ?",
                           (teachers[teacher], day, start), one=True)
            if not exists:
                query("INSERT INTO timetable (class_name, day, start_time, "
                      "end_time, teacher_id, subject_id, room_id, is_lab) "
                      "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                      (cls, day, start, end, teachers[teacher],
                       subjects[subject], rooms[room], 1 if is_lab else 0))
                added_extra += 1
        if added_extra:
            loaded.append(str(added_extra) + " of " + who
                          + " other classes")
    if count("exams") == 0:
        for exam_date, subject, title, start, end in REAL_EXAMS:
            teacher_name = SUBJECT_TEACHER.get(subject)
            invig = teachers.get(teacher_name) if teacher_name else None
            query("INSERT INTO exams (subject_id, class_name, exam_date, "
                  "start_time, end_time, room_id, invigilator_id, "
                  "exam_title) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                  (subjects[subject], "B.E. CE Sem-1", exam_date, start,
                   end, rooms["Classroom"], invig, title))
        loaded.append("18 evaluations")
    if loaded:
        flash("✅ Loaded: " + ", ".join(loaded) + ".", "success")
    else:
        flash("ℹ Your real timetable and evaluations are already loaded.",
              "success")
    return redirect(url_for("dashboard"))


# ================= TIMETABLE MAKER =================
# You tell it: which days, how many lectures a day, how many free
# lectures a day, and which subjects to use — it makes the timetable.
MAKER_SLOTS = ["09:00", "10:00", "11:00", "12:00", "14:00", "15:00"]
MAKER_ENDS = {"09:00": "10:00", "10:00": "11:00", "11:00": "12:00",
              "12:00": "13:00", "14:00": "15:00", "15:00": "16:00"}


def subject_teacher(subject_id):
    """Find the teacher for a subject: first from the saved timetable,
    then from the real teacher list."""
    row = query("SELECT teacher_id FROM timetable WHERE subject_id = ? "
                "LIMIT 1", (subject_id,), one=True)
    if row:
        return row["teacher_id"]
    name = query("SELECT subject_name FROM subjects WHERE subject_id = ?",
                 (subject_id,), one=True)
    mapping = globals().get("SUBJECT_TEACHER", {})
    teacher_name = mapping.get(name["subject_name"]) if name else None
    if teacher_name:
        teacher = query("SELECT teacher_id FROM teachers "
                        "WHERE teacher_name = ?", (teacher_name,), one=True)
        if teacher:
            return teacher["teacher_id"]
    return None


@app.route("/timetable-maker", methods=["GET", "POST"])
def timetable_maker():
    import json
    subjects = query("SELECT * FROM subjects ORDER BY subject_name")
    rooms = query("SELECT * FROM classrooms ORDER BY room_name")
    teachers = query("SELECT * FROM teachers")
    class_name = "B.E. CE Sem-1"
    days = DAYS[:5]
    lectures, free = 5, 1
    made = []
    if request.method == "POST" and request.form.get("step") == "save":
        saved, skipped = 0, 0
        made_list = json.loads(request.form.get("made", "[]"))
        if made_list:
            # Saving a new timetable replaces the old one for this class.
            query("DELETE FROM timetable WHERE class_name = ?",
                  (made_list[0]["class_name"],))
        for cls in made_list:
            if check_timetable_clashes(cls["class_name"], cls["day"],
                                       cls["start"], cls["end"],
                                       cls["teacher_id"], cls["room_id"]):
                skipped += 1
                continue
            query("INSERT INTO timetable (class_name, day, start_time, "
                  "end_time, teacher_id, subject_id, room_id) "
                  "VALUES (?, ?, ?, ?, ?, ?, ?)",
                  (cls["class_name"], cls["day"], cls["start"], cls["end"],
                   cls["teacher_id"], cls["subject_id"], cls["room_id"]))
            saved += 1
        flash("✅ Saved " + str(saved) + " classes"
              + (" (" + str(skipped) + " skipped — clash)" if skipped
                 else "") + "!", "success")
        return redirect(url_for("timetable"))
    if request.method == "POST":
        class_name = request.form.get("class_name", "").strip() \
            or "B.E. CE Sem-1"
        days = request.form.getlist("days") or DAYS[:5]
        lectures = int(request.form.get("lectures") or 5)
        free = int(request.form.get("free") or 1)
        picked = [int(s) for s in request.form.getlist("subjects")]
        if lectures + free > len(MAKER_SLOTS):
            flash("⚠ Lectures + free lectures cannot be more than 6 a day "
                  "(01:00-02:00 pm is lunch).", "error")
        elif not picked:
            flash("⚠ Tick at least one subject.", "error")
        else:
            slots = MAKER_SLOTS[:lectures + free]
            room = rooms[0]["room_id"] if rooms else None
            turn = 0
            for day in days:
                for i, start in enumerate(slots):
                    if i >= lectures:
                        continue  # free lecture — leave it empty
                    subject_id = picked[turn % len(picked)]
                    turn += 1
                    made.append({"class_name": class_name, "day": day,
                                 "start": start, "end": MAKER_ENDS[start],
                                 "subject_id": subject_id,
                                 "teacher_id":
                                     subject_teacher(subject_id),
                                 "room_id": room})
    preview = ""
    if made:
        sub_names = {s["subject_id"]: s["subject_name"] for s in subjects}
        tea_names = {t["teacher_id"]: t["teacher_name"] for t in teachers}
        room_names = {r["room_id"]: r["room_name"] for r in rooms}
        n_teachers = len({m["teacher_id"] for m in made if m["teacher_id"]})
        rows_html = "".join(
            "<tr><td>" + m["day"] + "</td><td>" + m["start"] + "–"
            + m["end"] + "</td><td>" + sub_names.get(m["subject_id"], "")
            + "</td><td>" + tea_names.get(m["teacher_id"], "")
            + "</td><td>" + room_names.get(m["room_id"], "")
            + "</td></tr>" for m in made)
        preview = ("<div class='panel'><h3>📅 Your New Timetable — "
                   + str(len(days)) + " days, " + str(n_teachers)
                   + " teachers, " + str(lectures) + " lectures a day, "
                   + str(free) + " free a day (" + str(len(made))
                   + " classes)</h3><table><tr><th>Day</th><th>Time</th>"
                   "<th>Subject</th><th>Teacher</th><th>Room</th></tr>"
                   + rows_html + "</table>"
                   + "<form method='post'><input type='hidden' name='step' "
                   "value='save'><input type='hidden' name='made' value='"
                   + json.dumps(made) + "'>"
                   "<button class='btn green' type='submit'>💾 Save this "
                   "timetable</button></form>"
                   "<p class='subtitle'>Saving replaces the old timetable "
                   "for this class.</p></div>")
    day_boxes = "".join(
        "<label><input type='checkbox' name='days' value='" + d + "'"
        + (" checked" if d in days else "") + "> " + d + "</label><br>"
        for d in DAYS[:5])
    subject_boxes = "".join(
        "<label><input type='checkbox' name='subjects' value='"
        + str(s["subject_id"]) + "' checked> " + s["subject_name"]
        + " (" + (s["subject_code"] or "") + ")</label><br>"
        for s in subjects)
    warn = ""
    if not subjects:
        warn = ("<p class='bad'>⚠ Load your real timetable first "
                "(dashboard button), so the teachers and subjects exist.</p>")
    body = ("<h2>🛠 Timetable Maker</h2>"
            "<p class='subtitle'>Tell it the days, lectures and free "
            "lectures — it builds the timetable for you.</p>"
            "<div class='panel'><h3>➕ Make a Timetable</h3>"
            "<form method='post'>"
            "<label>Class</label><br>"
            "<input type='text' name='class_name' value='" + class_name
            + "'><br><label>Days</label><br>" + day_boxes
            + "<label>Lectures per day</label><br>"
            "<input type='number' name='lectures' min='1' max='6' value='"
            + str(lectures) + "'><br>"
            "<label>Free lectures per day</label><br>"
            "<input type='number' name='free' min='0' max='3' value='"
            + str(free) + "'><br>"
            "<label>Subjects (each one brings its teacher)</label><br>"
            + subject_boxes
            + "<button class='btn green' type='submit'>Make Timetable"
            "</button></form>" + warn + "</div>" + preview)
    return layout("Timetable Maker", body)


if __name__ == "__main__":
    init_db()
    print("SmartSched is running! Open http://127.0.0.1:5000 "
          "in your browser")
    app.run(debug=True)
