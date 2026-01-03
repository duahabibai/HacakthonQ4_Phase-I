#!/usr/bin/env python3
"""
Todo CLI App - Main Application
This module integrates all the todo features into a single CLI application.
"""

from typing import List, Dict, Any
from datetime import datetime
import sys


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

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                del self.tasks[i]
                return True
        return False

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Update a task by its ID.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if task was updated, False if not found
        """
        for task in self.tasks:
            if task['id'] == task_id:
                if title is not None:
                    task['title'] = title.strip()
                if description is not None:
                    task['description'] = description.strip()
                return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the status of a task between 'complete' and 'incomplete'.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            bool: True if task status was toggled, False if not found
        """
        for task in self.tasks:
            if task['id'] == task_id:
                task['status'] = 'complete' if task['status'] == 'incomplete' else 'incomplete'
                return True
        return False

    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Return all tasks."""
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Dict[str, Any] or None:
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Dict[str, Any] or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None

    def _get_current_timestamp(self) -> str:
        """Get the current timestamp as a string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a prompt.

    Args:
        prompt (str): The prompt to display to the user

    Returns:
        str: The user's input
    """
    return input(prompt).strip()


def validate_task_input(title: str = "", description: str = "") -> bool:
    """
    Validate the task input.

    Args:
        title (str): The task title
        description (str): The task description

    Returns:
        bool: True if input is valid, False otherwise
    """
    if title and not title.strip():
        print("Error: Task title cannot be empty.")
        return False

    if title and len(title) > 200:
        print("Error: Task title cannot exceed 200 characters.")
        return False

    if description and len(description) > 1000:
        print("Error: Task description cannot exceed 1000 characters.")
        return False

    return True


def display_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Display all tasks in a formatted way.

    Args:
        tasks (List[Dict[str, Any]]): List of tasks to display
    """
    if not tasks:
        print("\nNo tasks found.")
        return

    print(f"\n--- All Tasks ({len(tasks)} total) ---")
    for task in tasks:
        status_symbol = "[x]" if task['status'] == 'complete' else "[ ]"
        print(f"{status_symbol} ID: {task['id']}")
        print(f"    Title: {task['title']}")
        print(f"    Description: {task['description']}")
        print(f"    Status: {task['status'].capitalize()}")
        print(f"    Created: {task['created_at']}")
        print("-" * 40)


def add_task_interactive(task_manager: TaskManager) -> None:
    """
    Interactive function to add a task with user prompts.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- Add New Task ---")

    # Get task title from user
    title = get_user_input("Enter task title: ")

    # Get task description from user
    description = get_user_input("Enter task description: ")

    # Validate input
    if not validate_task_input(title, description):
        print("Task creation failed due to invalid input.")
        return

    # Add task to the manager
    task = task_manager.add_task(title, description)

    # Return confirmation message
    print(f"\n[v] Task added successfully!")
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status: {task['status']}")
    print(f"Created at: {task['created_at']}")


def delete_task_interactive(task_manager: TaskManager) -> None:
    """
    Interactive function to delete a task with user prompts.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- Delete Task ---")

    # Display all tasks first
    all_tasks = task_manager.get_all_tasks()
    if not all_tasks:
        print("No tasks available to delete.")
        return

    display_tasks(all_tasks)

    try:
        task_id = int(get_user_input("\nEnter the ID of the task to delete: "))
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
        return

    # Attempt to delete the task
    if task_manager.delete_task(task_id):
        print(f"\n[v] Task with ID {task_id} deleted successfully!")
    else:
        print(f"\n[x] Task with ID {task_id} not found.")


def update_task_interactive(task_manager: TaskManager) -> None:
    """
    Interactive function to update a task with user prompts.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- Update Task ---")

    # Display all tasks first
    all_tasks = task_manager.get_all_tasks()
    if not all_tasks:
        print("No tasks available to update.")
        return

    display_tasks(all_tasks)

    try:
        task_id = int(get_user_input("\nEnter the ID of the task to update: "))
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
        return

    # Check if task exists
    task = task_manager.get_task_by_id(task_id)
    if not task:
        print(f"\n[x] Task with ID {task_id} not found.")
        return

    print(f"\nCurrent title: {task['title']}")
    new_title = get_user_input("Enter new title (or press Enter to keep current): ")
    if new_title == "":
        new_title = None  # Keep current title

    print(f"\nCurrent description: {task['description']}")
    new_description = get_user_input("Enter new description (or press Enter to keep current): ")
    if new_description == "":
        new_description = None  # Keep current description

    # Validate inputs if they're being updated
    if new_title is not None or new_description is not None:
        title_to_validate = new_title if new_title is not None else task['title']
        description_to_validate = new_description if new_description is not None else task['description']

        if not validate_task_input(title_to_validate, description_to_validate):
            print("Task update failed due to invalid input.")
            return

    # Update the task
    success = task_manager.update_task(task_id, new_title, new_description)
    if success:
        print(f"\n[v] Task with ID {task_id} updated successfully!")
        updated_task = task_manager.get_task_by_id(task_id)
        print(f"New title: {updated_task['title']}")
        print(f"New description: {updated_task['description']}")
    else:
        print(f"\n[x] Failed to update task with ID {task_id}.")


def view_tasks_interactive(task_manager: TaskManager) -> None:
    """
    Interactive function to view all tasks.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- View All Tasks ---")

    all_tasks = task_manager.get_all_tasks()
    display_tasks(all_tasks)


def mark_complete_interactive(task_manager: TaskManager) -> None:
    """
    Interactive function to mark a task as complete/incomplete.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- Mark Task Complete/Incomplete ---")

    # Display all tasks first
    all_tasks = task_manager.get_all_tasks()
    if not all_tasks:
        print("No tasks available to mark.")
        return

    display_tasks(all_tasks)

    try:
        task_id = int(get_user_input("\nEnter the ID of the task to toggle status: "))
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
        return

    # Check if task exists
    task = task_manager.get_task_by_id(task_id)
    if not task:
        print(f"\n[x] Task with ID {task_id} not found.")
        return

    # Toggle the task status
    current_status = task['status']
    success = task_manager.toggle_task_status(task_id)
    if success:
        new_status = task_manager.get_task_by_id(task_id)['status']
        print(f"\n[v] Task with ID {task_id} status changed from '{current_status}' to '{new_status}'!")
    else:
        print(f"\n[x] Failed to toggle status for task with ID {task_id}.")


def main():
    """Main function to run the complete todo CLI app."""
    print("Welcome to the Todo CLI App!")
    print("This app allows you to manage your tasks efficiently.")

    # Initialize the task manager
    task_manager = TaskManager()

    while True:
        print("\n--- Todo CLI Menu ---")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Update Task")
        print("4. View All Tasks")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")

        choice = get_user_input("\nSelect an option (1-6): ")

        if choice == '1':
            add_task_interactive(task_manager)
        elif choice == '2':
            delete_task_interactive(task_manager)
        elif choice == '3':
            update_task_interactive(task_manager)
        elif choice == '4':
            view_tasks_interactive(task_manager)
        elif choice == '5':
            mark_complete_interactive(task_manager)
        elif choice == '6':
            print("\nThank you for using the Todo CLI App!")
            break
        else:
            print("\nInvalid choice. Please select 1, 2, 3, 4, 5, or 6.")


if __name__ == "__main__":
    main()