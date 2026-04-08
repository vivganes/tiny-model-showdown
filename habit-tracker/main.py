#!/usr/bin/env python3
"""
Habit Tracker CLI - A simple command-line app for tracking daily habits and streaks.
Features: Add habits, check off habits, view streaks, list all habits, delete habits.
Data stored in JSON format at .habits.json
"""

import json
import os
from datetime import date, datetime, timedelta
from click import echo, group, option


HABITS_FILE = ".habits.json"


def load_habits():
    """Load habits from JSON file."""
    if not os.path.exists(HABITS_FILE):
        return []
    try:
        with open(HABITS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_habits(habits):
    """Save habits to JSON file."""
    with open(HABITS_FILE, "w") as f:
        json.dump(habits, f, indent=2)


def add_habit(name):
    """Add a new habit."""
    habits = load_habits()
    habits.append({"name": name, "checked_in": True, "last_checked": date.today().isoformat()})
    save_habits(habits)
    echo(f"✓ Added habit: {name}")


def check_habit(name):
    """Mark a habit as checked for today."""
    habits = load_habits()
    today = date.today()
    
    habit_found = False
    for i, habit in enumerate(habits):
        if habit["name"] == name:
            habits[i]["checked_in"] = True
            habits[i]["last_checked"] = today.isoformat()
            echo(f"✓ {name} checked for {today.strftime('%B %d, %Y')}")
            habit_found = True
    
    if not habit_found:
        echo(f"✗ Habit '{name}' not found.")
    
    save_habits(habits)


def check_all():
    """Check off all habits that haven't been checked today."""
    habits = load_habits()
    today = date.today()
    
    for habit in habits:
        if not habit["checked_in"]:
            habit["checked_in"] = True
            habit["last_checked"] = today.isoformat()
    
    save_habits(habits)
    echo(f"✓ All {len([h for h in habits if h['name']])} habits checked for {today.strftime('%B %d, %Y')}")


def calculate_streak(habit_name):
    """Calculate the current streak count for a habit."""
    habits = load_habits()
    
    # Find all occurrences of this habit
    habit_records = [h for h in habits if h["name"] == habit_name]
    
    if not habit_records:
        return 0
    
    # Calculate streak (consecutive days including today)
    streak = 0
    expected_date = date.today()
    
    for record in reversed(habit_records):
        record_date = datetime.strptime(record["last_checked"], "%Y-%m-%d").date()
        
        if record_date < expected_date - timedelta(days=1):
            # Gap found, streak broken
            break
        
        if record["checked_in"]:
            streak += 1
            prev_date = expected_date - timedelta(days=streak)
            if record_date < prev_date:
                break
        
        expected_date -= 1
    
    return streak


def show_streak(name):
    """Show the streak count for a habit."""
    streak = calculate_streak(name)
    echo(f"🔥 Current streak for '{name}': {streak} days")


def list_habits():
    """List all habits with their current status."""
    habits = load_habits()
    
    if not habits:
        echo("📝 No habits tracked yet.")
        return
    
    # Calculate streaks for each habit
    habits_with_streaks = []
    for habit in habits:
        habit_name = habit["name"]
        habit_streak = calculate_streak(habit_name)
        habits_with_streaks.append((habit, habit_streak))
    
    print("\n" + "=" * 60)
    print(f"{'Habit':<25} {'Status':<12} {'Streak':<10}")
    print("=" * 60)
    
    for habit, streak in habits_with_streaks:
        status = "✓ Today" if habit["checked_in"] else "○ Due today"
        
        display_name = habit["name"][:22].ljust(25) if len(habit["name"]) > 23 else habit["name"].ljust(25)
        
        print(f"{display_name} | {status:<12} | {streak:>9} days")
    
    print("=" * 60 + "\n")


def delete_habit(name):
    """Delete a habit."""
    habits = load_habits()
    
    initial_count = len(habits)
    habits = [h for h in habits if h["name"] != name]
    
    if len(habits) == initial_count:
        echo(f"✗ Habit '{name}' not found.")
        return
    
    save_habits(habits)
    echo(f"✓ Deleted habit: {name}")


def show_help():
    """Display usage help."""
    print("\n📋 Habit Tracker CLI - Track your daily habits and streaks")
    print("-" * 45)
    print("Commands:")
    print("  add <name>     Add a new habit")
    print("  check <name>   Check off a specific habit")
    print("  check-all      Check off all uncompleted habits for today")
    print("  streak <name>  Show streak count for a habit")
    print("  list           List all habits with their status")
    print("  delete <name>  Delete a habit")
    print("\n" + "-" * 45)
    print(f"Data stored in: {os.path.abspath(HABITS_FILE)}")


# Define CLI commands as functions
commands = ["add", "check", "check-all"]


@group()
def cli():
    """Habit Tracker CLI."""
    pass


# Add command handler
@cli.command("add")
@option("name", "-n", required=True, help="Name of the habit to add")
def add(name):
    """Add a new habit."""
    add_habit(name)


# Check command handler
@cli.command()
@option("name", "-n", required=True, help="Name of the habit to check")
def check(name):
    """Check off a specific habit."""
    check_habit(name)


# Check-all command handler
@cli.command("check-all")
def checkall():
    """Check off all habits that haven't been checked today."""
    check_all()


# Streak command handler
@cli.command("streak")
@option("name", "-n", required=True, help="Name of the habit to check streak for")
def streak(name):
    """Show streak count for a specific habit."""
    show_streak(name)


# List command handler
@cli.command("list")
def listcmd():
    """List all habits."""
    list_habits()


# Delete command handler
@cli.command("delete")
@option("name", "-n", required=True, help="Name of the habit to delete")
def delete(name):
    """Delete a specific habit."""
    delete_habit(name)


# Help command handler
@cli.command()
def helpcmd():
    """Show help and usage information."""
    show_help()


if __name__ == "__main__":
    cli()
