
import json
from pathlib import Path

DATA_FILE = Path("habits_data.json")

def load_data() -> dict:
    if not DATA_FILE.exists():
        return {"daily_habits": {}}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data: dict):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def add_habit(date_str: str, habit_name: str, status: bool = True):
    data = load_data()
    date_str = date_str.strip()
    if date_str not in data["daily_habits"]:
        data["daily_habits"][date_str] = {}
    
    data["daily_habits"][date_str][habit_name] = status

    save_data(data)

def get_habit_status(date_str: str, habit_name: str = None) -> bool or dict:
    data = load_data()
    if date_str not in data["daily_habits"]:
        return {"error": f"No habit data found for date: {date_str}"}
    
    day_data = data["daily_habits"][date_str]
    if habit_name:
        return day_data.get(habit_name, False)
    return day_data

def get_all_habits():
    data = load_data()
    return data["daily_habits"]
