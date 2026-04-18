from datetime import datetime, timedelta


def due_soon_notification(task_title: str, due_date: datetime):
    if due_date and due_date.date() == (datetime.utcnow() + timedelta(days=1)).date():
        print(f"[BACKGROUND] Reminder: Task '{task_title}' is due tomorrow ({due_date.date()}).")
