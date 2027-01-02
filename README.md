# 🚀 Daily Python Practice

An automated, hands-on repository for daily Python development and engineering exercises.

Every morning at **9:00 AM**, a new real-world challenge is scaffolded with specifications, type-annotated starter code, and automated unit tests.

---

## 🎯 Topic Domains
- 🧱 **OOP & Design Patterns**: Encapsulation, inheritance, dunder methods, dataclasses, design patterns.
- 🏷️ **GS1 & Barcode Utilities**: Modulo-10 check digits, GS1 Application Identifiers, Code 128, DataMatrix formatting.
- ⚡ **Flask & API Mini-Features**: Custom auth decorators, sliding-window rate limiters, schema validators, error handlers.
- 💾 **File & Data Handling**: Atomic file writes, structured log parsers, streaming CSV aggregators, SQLite DAOs.
- 🧮 **Algorithms & Data Structures**: LRU Cache, Prefix Trees (Tries), priority queues, binary search variations.

---

## 🛠️ Daily Workflow
1. **Morning Run (9:00 AM)**: The automated scheduler scaffolds `dayNNN/` with `solution.py` and `test_solution.py` and commits to GitHub.
2. **Implement Logic**: Open `dayNNN/solution.py` and fill in the logic marked with `TODO:`.
3. **Verify with Tests**:
   ```bash
   cd dayNNN
   python test_solution.py
   ```
4. **Push Solution**:
   ```bash
   git add .
   git commit -m "Day NNN: Solved <Topic>"
   git push origin main
   ```

---

## ⚙️ Setup & Scheduled Task Registration

### 1. Register Task Scheduler (Runs 9:00 AM daily + catch-up on boot)
Open PowerShell and run:
```powershell
powershell -ExecutionPolicy Bypass -File C:\Users\Rohit\daily-python-practice\setup_task.ps1
```

### 2. Manual Test Run
You can trigger a challenge generation manually at any time:
```powershell
cd C:\Users\Rohit\daily-python-practice
python daily_practice.py
```
Or double-click `run_daily.bat`.

---

## 📈 Practice Progress Index

| Day | Date | Category | Challenge | Status |
| :--- | :--- | :--- | :--- | :--- |
| [Day 001](day001/) | 2026-08-16 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 002](day 002/) | 2026-08-16 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 003](day003/) | 2026-08-17 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 004](day004/) | 2026-08-18 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 005](day005/) | 2026-08-19 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 006](day006/) | 2026-08-20 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 007](day007/) | 2026-08-21 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 008](day008/) | 2026-08-22 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 009](day009/) | 2026-08-23 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 010](day010/) | 2026-08-24 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 011](day011/) | 2026-08-25 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 012](day012/) | 2026-08-26 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 013](day013/) | 2026-08-27 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 014](day014/) | 2026-08-28 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 015](day015/) | 2026-08-29 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 016](day016/) | 2026-08-30 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 017](day017/) | 2026-08-31 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 018](day018/) | 2026-09-01 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 019](day019/) | 2026-09-02 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 020](day020/) | 2026-09-03 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 021](day021/) | 2026-09-04 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 022](day022/) | 2026-09-05 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 023](day023/) | 2026-09-06 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 024](day024/) | 2026-09-07 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 025](day025/) | 2026-09-08 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 026](day026/) | 2026-09-09 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 027](day027/) | 2026-09-10 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 028](day028/) | 2026-09-11 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 029](day029/) | 2026-09-12 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 030](day030/) | 2026-09-14 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 031](day031/) | 2026-09-15 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 032](day032/) | 2026-09-16 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 033](day033/) | 2026-09-17 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 034](day034/) | 2026-09-18 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 035](day035/) | 2026-09-19 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 036](day036/) | 2026-09-22 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 037](day037/) | 2026-10-06 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 038](day038/) | 2026-10-29 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 039](day039/) | 2026-10-30 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 040](day040/) | 2026-10-31 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 041](day041/) | 2026-11-01 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 042](day042/) | 2026-11-02 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 043](day043/) | 2026-11-03 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 044](day044/) | 2026-11-04 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 045](day045/) | 2026-11-05 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 046](day046/) | 2026-11-07 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 047](day047/) | 2026-11-10 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 048](day048/) | 2026-11-16 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 049](day049/) | 2026-11-17 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 050](day050/) | 2026-11-18 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 051](day051/) | 2026-11-22 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 052](day052/) | 2026-11-24 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 053](day053/) | 2026-11-29 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 054](day054/) | 2026-11-30 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 055](day055/) | 2026-12-02 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 056](day056/) | 2026-12-03 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 057](day057/) | 2026-12-04 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 058](day058/) | 2026-12-05 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 059](day059/) | 2026-12-06 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 060](day060/) | 2026-12-07 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 061](day061/) | 2026-12-08 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 062](day062/) | 2026-12-14 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 063](day063/) | 2026-12-15 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 064](day064/) | 2026-12-17 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
| [Day 065](day065/) | 2026-12-18 | GS1 / Barcode Utilities | EAN-13 & UPC-A Check Digit Calculator | 🟡 Scaffolded |
| [Day 066](day066/) | 2026-12-20 | OOP Practice | Bank Account & Transaction Engine (OOP) | 🟡 Scaffolded |
| [Day 067](day067/) | 2026-12-26 | GS1 / Barcode Utilities | GS1 Application Identifier (AI) Barcode Parser | 🟡 Scaffolded |
| [Day 068](day068/) | 2026-12-27 | Flask Mini-Features | Flask Auth & Sliding-Window Rate Limiter Decorators | 🟡 Scaffolded |
| [Day 069](day069/) | 2026-12-28 | File & Data Handling | Atomic Safe File Writer & Backup Manager | 🟡 Scaffolded |
| [Day 070](day070/) | 2026-12-30 | Algorithms & Data Structures | LRU (Least Recently Used) Cache Implementation | 🟡 Scaffolded |
| [Day 071](day071/) | 2026-12-31 | GS1 / Barcode Utilities | Code 128 Modulo-103 Checksum Calculator | 🟡 Scaffolded |
| [Day 072](day072/) | 2027-01-02 | Algorithms & Data Structures | Trie (Prefix Tree) for Fast Autocomplete | 🟡 Scaffolded |
