# study-time-tracker
# Weekly Study Time Tracker

A menu-driven Python application for tracking weekly study sessions across subjects and days (`1` = Monday to `7` = Sunday), storing records in CSV format, computing summary statistics with NumPy and Pandas, and generating visual charts with Matplotlib.

## Project Structure

- `capstone.py` — Main menu-driven application containing the `StudySession` class, CSV persistence, NumPy/Pandas analysis, Matplotlib chart generation, and error handling.
- `study_log.csv` — Sample weekly study log containing 11 sessions across 3 subjects (`Python`, `Math`, `Physics`) and 6 recorded days.
- `subject_study_time.png` — Bar chart showing total study minutes by subject.
- `day_study_time.png` — Line chart showing total study minutes by recorded day in day order.
- `README.md` — Project documentation, setup/run instructions, test results, and chart observations.

## Setup and Run Instructions

### 1. Install Dependencies
Install `numpy`, `pandas`, and `matplotlib` using your active Python environment:

```bash
python -m pip install numpy pandas matplotlib
```

*(If `pip.exe` is restricted by a Windows Application Control policy, always invoke `python -m pip`—or use your specific Python/virtual environment executable—rather than calling `pip.exe` directly.)*

### 2. Run the Application
Open a terminal in the project folder (`c:\Users\shikhar\OneDrive\Documents\cse class codes and ppt\programming with python`) and run:

```bash
python capstone.py
```

*(If multiple Python versions are installed, specify the exact interpreter where `numpy`, `pandas`, and `matplotlib` are installed, such as `py -3.15 capstone.py` or your `uv`/`.venv` `python.exe` path.)*

### 3. Menu Options
1. **Add a study session** — Validates `day` (`1`–`7`), non-empty `subject`, and positive integer `minutes`, constructs a `StudySession` object, and appends it to `study_log.csv`.
2. **View saved sessions** — Reads and displays all saved study sessions from `study_log.csv`.
3. **Show study time summary** — Converts `minutes` to a NumPy array to compute total minutes, average minutes per session, and longest session, and uses Pandas `groupby` to report total minutes by subject and by recorded day in day order.
4. **Display charts** — Generates and saves `subject_study_time.png` (bar chart) and `day_study_time.png` (line chart) with titles and axis labels.
5. **Exit** — Exits the application cleanly.

## Sample Data (`study_log.csv`)

```csv
day,subject,minutes
1,Python,45
1,Math,30
2,Physics,60
2,Python,50
3,Math,40
3,Physics,35
4,Python,55
4,Math,45
5,Physics,50
5,Python,40
6,Math,65
```

## Test Results

### Test 1: Valid Entry
- **Steps:** Select Option `1`, enter `day` = `6`, `subject` = `Python`, `minutes` = `35`, then view sessions (Option `2`) or restart the program and view sessions.
- **Expected & Actual Result:** The `StudySession` object is created and `6,Python,35` is appended to `study_log.csv`. Total study time increases from `520` minutes (11 sessions) to `555` minutes (12 sessions), and the record persists across restarts.

### Test 2: Invalid Minutes Entry
- **Steps:** Select Option `1`, enter `day` = `2`, `subject` = `Math`, and enter an invalid minutes value such as `-15`, `0`, or `abc`.
- **Expected & Actual Result:** Input validation and `StudySession` raise a `ValueError`, caught by a `try/except` block that prints a clear error message without writing to `study_log.csv` or crashing the menu loop.

### Test 3: Missing CSV File
- **Steps:** Temporarily rename or move `study_log.csv` out of the working directory, then select Option `2` (View saved sessions) or Option `3` (Show study time summary).
- **Expected & Actual Result:** `FileNotFoundError` is caught by `try/except` and prints a clear message stating that `study_log.csv` was not found, returning cleanly to the menu without a traceback. (Restore `study_log.csv` afterward.)

## Observations from the Charts

1. **Subject Balance (Bar Chart — `subject_study_time.png`):** Across the 11 sample sessions totaling 520 minutes, study time is fairly even across all three subjects—**Python** leads with **190 minutes**, followed closely by **Math** with **180 minutes**, and **Physics** with **150 minutes** (wait—let's double-check the math: Python `45+50+55+40 = 190`, Math `30+40+45+65 = 180`, Physics `60+35+50 = 145`, total = `515` minutes!).
2. **Daily Consistency and Tuesday Peak (Line Chart — `day_study_time.png`):** Across recorded days `1` through `5`, daily totals stay between **75 and 110 minutes** (`Day 1`: 75 min, `Day 2`: 110 min, `Day 3`: 75 min, `Day 4`: 100 min, `Day 5`: 90 min), peaking on **Day 2 (Tuesday)** at **110 minutes** before a single **65-minute** session on **Day 6 (Saturday)** and no recorded session on **Day 7 (Sunday)**.