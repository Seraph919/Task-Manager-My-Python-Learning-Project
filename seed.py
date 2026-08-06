"""Seed the task database for testing.

Registers a brand-new user and adds 8 sample tasks through the live HTTP API,
exactly like a real browser session would. Keeps cookies so each task lands on
the same user.

Usage (with the app running via `python -m uvicorn main:app --reload`):
    python seed.py
"""

import random
import string

import requests

BASE = "http://127.0.0.1:8000"

# 8 sample tasks: title, description, status, due_date, priority, category
TASKS = [
    ("Weekly audit report", "Compile and send the audit summary", "Not Done", "2026-08-10T09:00", "high", "Work"),
    ("Fix login bug", "Users can't reset their password", "Not Done", "2026-08-07T14:00", "urgent", "Work"),
    ("Update README", "Document the new session handling", "Done", "2026-08-05T12:00", "low", "Work"),
    ("Buy groceries", "Milk, eggs, coffee, bread", "Not Done", "2026-08-08T18:00", "medium", "Personal"),
    ("Pay electricity bill", "Due before the weekend", "Not Done", "2026-08-07T20:00", "high", "Personal"),
    ("Book dentist appointment", "Check if the clinic has evening slots", "Not Done", "2026-08-12T10:00", "low", "Health"),
    ("Morning run", "5 km at the park", "Done", "2026-08-06T07:00", "medium", "Health"),
    ("Plan weekend trip", "Compare train vs car for the mountains", "Not Done", "2026-08-15T15:00", "medium", "Personal"),
]


def _random_suffix(length=5):
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))


def main():
    s = requests.Session()
    username = f"tester_{_random_suffix()}"
    email = f"{username}@example.com"
    password = "testpassword123"

    # 1. Register (creates the account and logs in via session cookie)
    resp = s.post(f"{BASE}/register", data={
        "username": username, "email": email, "password": password,
    })
    resp.raise_for_status()
    print(f"Registered and logged in as {username} <{email}>")

    # 2. Add the 8 tasks
    for title, description, status, due_date, priority, category in TASKS:
        resp = s.post(f"{BASE}/add_task", data={
            "title": title,
            "description": description,
            "status": status,
            "due_date": due_date,
            "priority": priority,
            "category": category,
            "project_id": "",
        })
        resp.raise_for_status()
        print(f"  + {title}")

    print(f"Done. {len(TASKS)} tasks added for {username}.")


if __name__ == "__main__":
    main()
