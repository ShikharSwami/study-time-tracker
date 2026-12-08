from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_FILE = Path("study_log.csv")
SUBJECT_CHART_FILE = Path("subject_study_time.png")
DAY_CHART_FILE = Path("day_study_time.png")

DAY_NAMES: dict[int, str] = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}

SAMPLE_SESSIONS: list[tuple[int, str, int]] = [
    (1, "Python", 45),
    (1, "Math", 30),
    (2, "Physics", 60),
    (2, "Python", 50),
    (3, "Math", 40),
    (3, "Physics", 35),
    (4, "Python", 55),
    (4, "Math", 45),
    (5, "Physics", 50),
    (5, "Python", 40),
    (6, "Math", 65),
]


class StudySession:
    """Represents a single weekly study session."""

    def __init__(self, day: int, subject: str, minutes: int) -> None:
        cleaned_subject = subject.strip()
        if not isinstance(day, int) or isinstance(day, bool) or not (1 <= day <= 7):
            raise ValueError("Day must be a whole number from 1 (Monday) to 7 (Sunday).")
        if not cleaned_subject:
            raise ValueError("Subject cannot be empty.")
        if not isinstance(minutes, int) or isinstance(minutes, bool) or minutes <= 0:
            raise ValueError("Minutes studied must be a positive whole number greater than 0.")

        self.day: int = day
        self.subject: str = cleaned_subject
        self.minutes: int = minutes

    def day_label(self) -> str:
        """Returns '1 (Monday)' style label."""
        return f"{self.day} ({DAY_NAMES[self.day]})"

    def to_row(self) -> dict[str, int | str]:
        return {
            "day": self.day,
            "subject": self.subject,
            "minutes": self.minutes,
        }

    def __str__(self) -> str:
        return f"Day {self.day_label()} | {self.subject} | {self.minutes} min"


def ensure_csv_exists(csv_path: Path = CSV_FILE) -> None:
    """Creates the CSV with headers if missing."""
    if not csv_path.exists():
        df = pd.DataFrame(columns=["day", "subject", "minutes"])
        df.to_csv(csv_path, index=False)


def seed_sample_data(csv_path: Path = CSV_FILE) -> None:
    """Writes sample sessions if the file does not exist or is empty."""
    rows = [StudySession(d, s, m).to_row() for d, s, m in SAMPLE_SESSIONS]
    pd.DataFrame(rows, columns=["day", "subject", "minutes"]).to_csv(csv_path, index=False)


def load_sessions_df(csv_path: Path = CSV_FILE) -> pd.DataFrame:
    """Loads and validates study sessions from CSV."""
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Error: '{csv_path}' was not found. Add a session first or create '{csv_path}'."
        )

    try:
        df = pd.read_csv(csv_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"Error: '{csv_path}' is completely empty.") from exc

    if df.empty:
        return pd.DataFrame(columns=["day", "subject", "minutes"])

    expected_cols = {"day", "subject", "minutes"}
    if not expected_cols.issubset(df.columns):
        raise ValueError(f"Error: '{csv_path}' must contain columns: day, subject, minutes.")

    validated_rows: list[dict[str, int | str]] = []
    for idx, row in df.iterrows():
        try:
            day_val = int(row["day"])
            min_val = int(row["minutes"])
            subj_val = str(row["subject"])
            session = StudySession(day_val, subj_val, min_val)
            validated_rows.append(session.to_row())
        except (ValueError, TypeError) as exc:
            raise ValueError(f"Error on CSV row {idx + 2}: {exc}") from exc

    return pd.DataFrame(validated_rows, columns=["day", "subject", "minutes"])


def prompt_int_in_range(prompt: str, min_val: int, max_val: int | None = None) -> int:
    """Prompts for a positive integer within optional bounds."""
    raw = input(prompt).strip()
    if not raw.isdigit():
        raise ValueError("Please enter a valid whole number (digits only, no negatives or decimals).")
    value = int(raw)
    if value < min_val or (max_val is not None and value > max_val):
        if max_val is not None:
            raise ValueError(f"Value must be between {min_val} and {max_val}.")
        raise ValueError(f"Value must be at least {min_val}.")
    return value


def add_session(csv_path: Path = CSV_FILE) -> None:
    """Option 1: Prompt user, build StudySession, and append to CSV."""
    print("\n--- Add Study Session ---")
    print("Days: 1=Mon, 2=Tue, 3=Wed, 4=Thu, 5=Fri, 6=Sat, 7=Sun")
    try:
        day = prompt_int_in_range("Enter day (1-7): ", 1, 7)
        subject = input("Enter subject: ").strip()
        minutes = prompt_int_in_range("Enter minutes studied (positive whole number): ", 1, None)

        session = StudySession(day, subject, minutes)
        ensure_csv_exists(csv_path)

        new_df = pd.DataFrame([session.to_row()], columns=["day", "subject", "minutes"])
        write_header = not csv_path.exists() or csv_path.stat().st_size == 0
        new_df.to_csv(csv_path, mode="a", index=False, header=write_header)
        print(f"Saved session: {session}")
    except ValueError as exc:
        print(f"Invalid input: {exc}")
    except OSError as exc:
        print(f"File write error: {exc}")


def view_sessions(csv_path: Path = CSV_FILE) -> None:
    """Option 2: Display all saved sessions from CSV."""
    print("\n--- Saved Study Sessions ---")
    try:
        df = load_sessions_df(csv_path)
        if df.empty:
            print("No study sessions recorded yet.")
            return

        for i, row in df.iterrows():
            s = StudySession(int(row["day"]), str(row["subject"]), int(row["minutes"]))
            print(f"{i + 1:2d}. {s}")
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(exc)


def show_summary(csv_path: Path = CSV_FILE) -> None:
    """Option 3: NumPy statistics + Pandas grouped totals by subject and by day."""
    print("\n--- Weekly Study Time Summary ---")
    try:
        df = load_sessions_df(csv_path)
        if df.empty:
            print("No data available to summarize. Add a session first.")
            return

        minutes_arr: np.ndarray = df["minutes"].to_numpy(dtype=np.float64)
        total_minutes = int(np.sum(minutes_arr))
        avg_minutes = float(np.mean(minutes_arr))
        longest_session = int(np.max(minutes_arr))

        print("\n[Overall Statistics — NumPy]")
        print(f"Total Study Time       : {total_minutes} minutes")
        print(f"Average per Session    : {avg_minutes:.2f} minutes")
        print(f"Longest Single Session : {longest_session} minutes")

        by_subject = (
            df.groupby("subject", as_index=False)["minutes"]
            .sum()
            .sort_values(by="minutes", ascending=False)
        )
        print("\n[Total Minutes by Subject — Pandas]")
        for _, row in by_subject.iterrows():
            print(f"  {row['subject']:<15} : {int(row['minutes'])} min")

        by_day = (
            df.groupby("day", as_index=False)["minutes"]
            .sum()
            .sort_values(by="day", ascending=True)
        )
        print("\n[Total Minutes by Recorded Day (In Day Order) — Pandas]")
        for _, row in by_day.iterrows():
            d_num = int(row["day"])
            print(f"  Day {d_num} ({DAY_NAMES[d_num]:<9}) : {int(row['minutes'])} min")

    except (FileNotFoundError, ValueError, OSError) as exc:
        print(exc)


def display_charts(csv_path: Path = CSV_FILE) -> None:
    """Option 4: Generate bar chart by subject and line chart by day order."""
    print("\n--- Generating Study Charts ---")
    try:
        df = load_sessions_df(csv_path)
        if df.empty:
            print("No data available to plot. Add a session first.")
            return

        # 1. Bar chart: Total minutes by subject
        by_subject = (
            df.groupby("subject", as_index=False)["minutes"]
            .sum()
            .sort_values(by="minutes", ascending=False)
        )
        fig1, ax1 = plt.subplots(figsize=(8, 5))
        ax1.bar(by_subject["subject"], by_subject["minutes"], color="#2b6cb0")
        ax1.set_title("Total Study Time by Subject")
        ax1.set_xlabel("Subject")
        ax1.set_ylabel("Total Minutes Studied")
        ax1.grid(axis="y", linestyle="--", alpha=0.4)
        fig1.tight_layout()
        fig1.savefig(SUBJECT_CHART_FILE, dpi=150)

        # 2. Line chart: Total minutes by recorded day in day order
        by_day = (
            df.groupby("day", as_index=False)["minutes"]
            .sum()
            .sort_values(by="day", ascending=True)
        )
        day_ticks = [f"{int(d)} ({DAY_NAMES[int(d)][:3]})" for d in by_day["day"]]

        fig2, ax2 = plt.subplots(figsize=(8, 5))
        ax2.plot(by_day["day"], by_day["minutes"], marker="o", linewidth=2, color="#2f855a")
        ax2.set_title("Total Study Time by Recorded Day")
        ax2.set_xlabel("Day of Week (1 = Monday)")
        ax2.set_ylabel("Total Minutes Studied")
        ax2.set_xticks(by_day["day"])
        ax2.set_xticklabels(day_ticks)
        ax2.grid(True, linestyle="--", alpha=0.4)
        fig2.tight_layout()
        fig2.savefig(DAY_CHART_FILE, dpi=150)

        print(f"Saved bar chart  -> {SUBJECT_CHART_FILE}")
        print(f"Saved line chart -> {DAY_CHART_FILE}")
        plt.show()
        plt.close(fig1)
        plt.close(fig2)

    except (FileNotFoundError, ValueError, OSError) as exc:
        print(exc)


def print_menu() -> None:
    print("\n======================================")
    print("   Weekly Study Time Tracker Menu")
    print("======================================")
    print("1. Add a study session")
    print("2. View saved sessions")
    print("3. Show study time summary")
    print("4. Display charts")
    print("5. Exit")
    print("======================================")


def main() -> None:
    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Exiting Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()