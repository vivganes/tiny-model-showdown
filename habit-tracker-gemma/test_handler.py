
import unittest
from pathlib import Path
import os

# Import the functions we want to test from our data_handler module
from data_handler import add_habit, get_habit_status, get_all_habits

class TestHabitTracker(unittest.TestCase):
    
    def setUp(self):
        # Setup a temporary location for testing data persistence
        self.test_dir = Path("./test_data")
        self.test_dir.mkdir(exist_ok=True)
        self.test_file = self.test_dir / "habits_data.json"

    def tearDown(self):
        # Clean up the test data directory after tests
        os.remove(self.test_file)
        self.test_dir.rmdir()

    def test_add_and_get(self):
        print("\n--- Running Test: test_add_and_get ---")
        
        # 1. Add a habit for today
        today = Path(Path.cwd() / "data_handler.py").parent.parent # Approximation to get a date string context if running directly
        test_date = "2026-04-06" # Use a fixed date for deterministic testing
        habit_name = "Drink Water"
        status = True

        add_habit(test_date, habit_name, status)
        print(f"Data added: {test_date} - {habit_name}: {status}")

        # 2. Check the status immediately
        status_result = get_habit_status(test_date, habit_name)
        self.assertEqual(status_result, True)
        print("✅ Test Passed: Habit status retrieved correctly.")

        # 3. List all habits (should only show today's entry if we mock the file system)
        all_habits = get_all_habits()
        self.assertIn(test_date, all_habits)
        self.assertIn(habit_name, all_habits[test_date])
        print("✅ Test Passed: Habit entry found in all habits list.")

    def test_get_nonexistent_habit(self):
        print("\n--- Running Test: test_get_nonexistent_habit ---")
        
        # Check a habit that was never added (should default to False)
        result = get_habit_status("2026-04-07", "Never Add")
        self.assertEqual(result, False)
        print("✅ Test Passed: Nonexistent habit correctly defaults to False.")

if __name__ == '__main__':
    unittest.main()
