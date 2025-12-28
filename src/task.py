"""
Task data model for the Todo Console Application
Represents a single task with ID, title, description, and completion status
"""


class Task:
    """Represents a single task with ID, title, description, and completion status."""

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"{status} [{self.id}] {self.title} - {self.description}"