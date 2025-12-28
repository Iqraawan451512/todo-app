"""
Main application file for the Todo Console Application
Phase 1 Hackathon Deliverable
"""
from typing import Dict, List, Optional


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


class ConsoleInterface:
    """Handles console input and output for the task management application."""

    def __init__(self, task_manager: TaskManager):
        self.task_manager = task_manager

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("TASK MANAGEMENT APPLICATION")
        print("="*50)
        print("1. View all tasks")
        print("2. Create a new task")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Mark task as complete/incomplete")
        print("6. Exit")
        print("-"*50)

    def get_user_choice(self) -> str:
        """Get and validate user menu choice."""
        while True:
            try:
                choice = input("Enter your choice (1-6): ").strip()
                if choice in ['1', '2', '3', '4', '5', '6']:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            except (EOFError, KeyboardInterrupt):
                print("\nApplication interrupted. Exiting...")
                return '6'

    def display_tasks(self):
        """Display all tasks in a formatted way."""
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("\nNo tasks found. Create a new task to get started!")
            return

        print("\nYOUR TASKS:")
        print("-" * 60)
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"{status} [{task.id}] {task.title} - {task.description}")
        print("-" * 60)

    def create_task(self):
        """Handle task creation with user input."""
        print("\nCREATE A NEW TASK")
        print("-" * 30)

        title = input("Enter task title: ").strip()
        if not title:
            print("Task title cannot be empty.")
            return

        description = input("Enter task description: ").strip()

        task = self.task_manager.create_task(title, description)
        print(f"Task '{task.title}' created successfully with ID {task.id}")

    def update_task(self):
        """Handle task updates with user input."""
        print("\nUPDATE A TASK")
        print("-" * 30)

        if not self.task_manager.get_all_tasks():
            print("No tasks available to update.")
            return

        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        task = self.task_manager.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        print(f"Current task: {task}")

        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

        # Use None to indicate no change, or the new value if provided
        updated_title = new_title if new_title else None
        updated_description = new_description if new_description else None

        if self.task_manager.update_task(task_id, updated_title, updated_description):
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Failed to update task {task_id}.")

    def delete_task(self):
        """Handle task deletion with user input."""
        print("\nDELETE A TASK")
        print("-" * 30)

        if not self.task_manager.get_all_tasks():
            print("No tasks available to delete.")
            return

        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        task = self.task_manager.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        confirmation = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
        if confirmation in ['y', 'yes']:
            if self.task_manager.delete_task(task_id):
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}.")
        else:
            print("Task deletion cancelled.")

    def toggle_task_completion(self):
        """Handle toggling task completion status."""
        print("\nMARK TASK AS COMPLETE/INCOMPLETE")
        print("-" * 40)

        if not self.task_manager.get_all_tasks():
            print("No tasks available.")
            return

        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        task = self.task_manager.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        new_status = not task.completed
        if self.task_manager.toggle_task_completion(task_id):
            status_text = "completed" if new_status else "incomplete"
            print(f"Task {task_id} marked as {status_text}.")
        else:
            print(f"Failed to update task {task_id}.")

    def run(self):
        """Main application loop."""
        print("Welcome to the Task Management Application!")
        print("This is a Phase 1 hackathon deliverable using Spec-Driven Development.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.display_tasks()
            elif choice == '2':
                self.create_task()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.toggle_task_completion()
            elif choice == '6':
                print("\nThank you for using the Task Management Application!")
                print("Goodbye!")
                break


def main():
    """Main entry point for the application."""
    task_manager = TaskManager()
    interface = ConsoleInterface(task_manager)
    interface.run()


if __name__ == "__main__":
    main()