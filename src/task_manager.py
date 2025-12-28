"""
Task management module for the Todo Console Application
Handles all task-related operations in memory
"""
from typing import Dict, List, Optional
from task import Task


class TaskManager:
    """Manages the collection of tasks in memory."""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """Create a new task with a unique ID."""
        task = Task(self.next_id, title, description)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return list(self.tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> bool:
        """Update a task's title or description."""
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        if task_id not in self.tasks:
            return False
        del self.tasks[task_id]
        return True

    def toggle_task_completion(self, task_id: int) -> bool:
        """Toggle a task's completion status."""
        if task_id not in self.tasks:
            return False
        self.tasks[task_id].completed = not self.tasks[task_id].completed
        return True

    def get_next_id(self) -> int:
        """Get the next available task ID."""
        return self.next_id