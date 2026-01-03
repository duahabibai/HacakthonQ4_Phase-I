#!/usr/bin/env python3
"""
Todo CLI App - Add Task Feature
This module implements the 'Add Task' functionality for a command-line todo application.
It allows users to add tasks with title and description to an in-memory list.
"""

from typing import List, Dict, Any
from datetime import datetime


class TaskManager:
    """Manages the collection of tasks in memory."""

    def __init__(self):
        """Initialize the task manager with an empty list of tasks."""
        self.tasks: List[Dict[str, Any]] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str) -> Dict[str, Any]:
        """
        Add a new task to the in-memory list with status 'incomplete'.

        Args:
            title (str): The title of the task
            description (str): The description of the task

        Returns:
            Dict[str, Any]: The created task object
        """
        task = {
            'id': self.next_id,
            'title': title.strip(),
            'description': description.strip(),
            'status': 'incomplete',
            'created_at': self._get_current_timestamp()
        }

        self.tasks.append(task)
        self.next_id += 1

        return task

    def _get_current_timestamp(self) -> str:
        """Get the current timestamp as a string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Return all tasks."""
        return self.tasks


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a prompt.

    Args:
        prompt (str): The prompt to display to the user

    Returns:
        str: The user's input
    """
    return input(prompt).strip()


def validate_task_input(title: str, description: str) -> bool:
    """
    Validate the task input.

    Args:
        title (str): The task title
        description (str): The task description

    Returns:
        bool: True if input is valid, False otherwise
    """
    if not title:
        print("Error: Task title cannot be empty.")
        return False

    if len(title) > 200:
        print("Error: Task title cannot exceed 200 characters.")
        return False

    if len(description) > 1000:
        print("Error: Task description cannot exceed 1000 characters.")
        return False

    return True


# Global task manager instance to maintain tasks in memory during the session
task_manager = TaskManager()


def add_task_interactive() -> None:
    """Interactive function to add a task with user prompts."""
    print("--- Add New Task ---")

    # Get task title from user
    title = get_user_input("Enter task title: ")

    # Get task description from user
    description = get_user_input("Enter task description: ")

    # Validate input
    if not validate_task_input(title, description):
        print("Task creation failed due to invalid input.")
        return

    # Add task to the global task manager
    task = task_manager.add_task(title, description)

    # Return confirmation message
    print(f"\n[v] Task added successfully!")
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status: {task['status']}")
    print(f"Created at: {task['created_at']}")


def add_task_programmatically(title: str, description: str) -> Dict[str, Any]:
    """
    Function to add a task programmatically without user interaction.

    Args:
        title (str): The title of the task
        description (str): The description of the task

    Returns:
        Dict[str, Any]: The created task object
    """
    task = task_manager.add_task(title, description)

    print(f"[v] Task added successfully!")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status: {task['status']}")

    return task


def display_all_tasks() -> None:
    """Display all tasks in the task manager."""
    tasks = task_manager.get_all_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    print(f"\n--- All Tasks ({len(tasks)} total) ---")
    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print(f"Created at: {task['created_at']}")
        print("-" * 30)


def main():
    """Main function to demonstrate the Add Task feature."""
    print("Todo CLI App - Add Task Feature")
    print("This script allows you to add tasks with title and description.")

    # Demonstrate adding a task programmatically
    print("\n--- Adding a sample task programmatically ---")
    sample_task = add_task_programmatically("Sample Task", "This is a sample task description")

    # Show all tasks
    display_all_tasks()

    # Now run the interactive version
    print("\n--- Interactive Task Addition ---")
    add_task_interactive()

    # Show all tasks again to confirm persistence
    display_all_tasks()


if __name__ == "__main__":
    main()