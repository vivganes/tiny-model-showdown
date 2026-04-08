
import argparse
from pathlib import Path
from datetime import date

from data_handler import add_habit, get_habit_status, get_all_habits

def get_today_date() -> str:
    return date.today().isoformat()

def main():
    parser = argparse.ArgumentParser(description="Daily Habit Tracker CLI.")
    
    # Subcommand for adding a habit
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add or update a daily habit.")
    add_parser.add_argument("date", type=str, help="Date in YYYY-MM-DD format (e.g., 2026-04-06).")
    add_parser.add_argument("habit", type=str, help="Name of the habit.")
    add_parser.add_argument("status", type=str, choices=["True", "False"], help="Status of the habit (True/False). Defaults to True.")

    # Check command
    check_parser = subparsers.add_parser("check", help="Check the status of a specific habit for a date.")
    check_parser.add_argument("date", type=str, help="Date in YYYY-MM-DD format.")
    check_parser.add_argument("habit", type=str, help="Name of the habit to check.")

    # List command
    list_parser = subparsers.add_parser("list", help="List all habits for a given date.")
    list_parser.add_argument("date", type=str, help="Date in YYYY-MM-DD format.")

    args = parser.parse_args()

    try:
        if args.command == "add":
            # Convert status string to boolean
            status_bool = args.status.lower() == "true"
            add_habit(args.date, args.habit, status_bool)
            print(f"✅ Habit '{args.habit}' added/updated successfully for {args.date}.")
        
        elif args.command == "check":
            status = get_habit_status(args.date, args.habit)
            if isinstance(status, bool):
                print(f"➡️ Status of habit '{args.habit}' on {args.date}: {'Completed' if status else 'Pending'}.")
            else:
                 # Handles the case where get_habit_status returns error dict
                print(f"⚠️ Error: {status.get('error', 'Unknown error')}")

        elif args.command == "list":
            all_habits = get_all_habits()
            if args.date in all_habits:
                print(f"📋 Habits for {args.date}:")
                for habit, status in all_habits[args.date].items():
                    status_text = "✅ Done" if status else "❌ Pending"
                    print(f"  - {habit}: {status_text}")
            else:
                print(f"❌ No habit data found for the date: {args.date}.")

    except Exception as e:
        print(f"🛑 An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
