"""
T-021 to T-027, T-029: Application Control Layer
Reference: plan.md Section 2, Section 5, Section 7

Entry point and application lifecycle management.
Orchestrates CLI and TaskManager interactions.
Implements main menu loop and operation routing.
"""

from src.task_manager import TaskManager
from src.cli import (
    display_welcome_message,
    display_main_menu,
    get_menu_choice,
    get_task_id_input,
    get_text_input,
    get_confirmation,
    display_task_list,
    display_success_message,
    display_error_message,
    display_exit_message
)


def handle_add_task(manager: TaskManager) -> None:
    """
    T-022: Handle Add Task
    Reference: spec.md US1, plan.md Section 5

    Workflow handler for adding a new task.

    Args:
        manager: TaskManager instance
    """
    print()
    print("--- Add New Task ---")

    # Get title (required)
    title = get_text_input("Enter task title: ", required=True, max_length=500)
    if title is None:
        return  # Should not happen for required field, but safety check

    # Get description (optional)
    description = get_text_input(
        "Enter task description (optional, press Enter to skip): ",
        required=False,
        max_length=500
    )
    if description is None:
        description = ""  # Use empty string if validation failed

    # Add task
    success, result = manager.add_task(title, description)

    if success:
        display_success_message(f"Task created successfully with ID: {result}")
    else:
        display_error_message(result)


def handle_view_tasks(manager: TaskManager) -> None:
    """
    T-023: Handle View Tasks
    Reference: spec.md US2, plan.md Section 5

    Workflow handler for viewing all tasks.

    Args:
        manager: TaskManager instance
    """
    tasks = manager.get_all_tasks()
    display_task_list(tasks)


def handle_update_task(manager: TaskManager) -> None:
    """
    T-024: Handle Update Task
    Reference: spec.md US4, plan.md Section 5

    Workflow handler for updating an existing task.

    Args:
        manager: TaskManager instance
    """
    print()
    print("--- Update Task ---")

    # Get task ID
    task_id = get_task_id_input("Enter task ID to update: ")
    if task_id is None:
        return  # Invalid input, return to menu

    # Check if task exists and show current values
    existing_task = manager.get_task(task_id)
    if existing_task is None:
        display_error_message(f"Task ID {task_id} not found")
        return

    print(f"Current title: {existing_task.title}")
    print(f"Current description: {existing_task.description if existing_task.description else '(none)'}")
    print()

    # Get new title (optional - press Enter to keep current)
    print("Enter new title (press Enter to keep current):")
    new_title_input = input().strip()
    new_title = new_title_input if new_title_input else None

    # Validate title length if provided
    if new_title and len(new_title) > 500:
        display_error_message(f"Title cannot exceed 500 characters (you entered {len(new_title)})")
        return

    # Get new description (optional - press Enter to keep current)
    print("Enter new description (press Enter to keep current):")
    new_description_input = input().strip()
    new_description = new_description_input if new_description_input else None

    # Validate description length if provided
    if new_description and len(new_description) > 500:
        display_error_message(f"Description cannot exceed 500 characters (you entered {len(new_description)})")
        return

    # Update task
    success, message = manager.update_task(task_id, new_title, new_description)

    if success:
        display_success_message("Task updated successfully")
    else:
        display_error_message(message)


def handle_delete_task(manager: TaskManager) -> None:
    """
    T-025: Handle Delete Task
    Reference: spec.md FR-009, US5, plan.md Section 5

    Workflow handler for deleting a task with confirmation.

    Args:
        manager: TaskManager instance
    """
    print()
    print("--- Delete Task ---")

    # Get task ID
    task_id = get_task_id_input("Enter task ID to delete: ")
    if task_id is None:
        return  # Invalid input, return to menu

    # Check if task exists and show title
    existing_task = manager.get_task(task_id)
    if existing_task is None:
        display_error_message(f"Task ID {task_id} not found")
        return

    print(f"Task: {existing_task.title}")

    # Get confirmation
    confirmed = get_confirmation("Are you sure you want to delete this task?")

    if confirmed:
        success, message = manager.delete_task(task_id)
        if success:
            display_success_message("Task deleted successfully")
        else:
            display_error_message(message)
    else:
        print("Deletion cancelled")


def handle_toggle_complete(manager: TaskManager) -> None:
    """
    T-026: Handle Toggle Complete
    Reference: spec.md US3, plan.md Section 5

    Workflow handler for toggling task completion status.

    Args:
        manager: TaskManager instance
    """
    print()
    print("--- Toggle Task Completion ---")

    # Get task ID
    task_id = get_task_id_input("Enter task ID: ")
    if task_id is None:
        return  # Invalid input, return to menu

    # Toggle completion
    success, result = manager.toggle_complete(task_id)

    if success:
        status_text = "complete" if result else "incomplete"
        display_success_message(f"Task marked as {status_text}")
    else:
        display_error_message(result)


def main() -> None:
    """
    T-027, T-029: Main Application Loop
    Reference: plan.md Section 2, Section 5, Section 7

    Main application entry point.
    Implements the menu loop and coordinates all operations.
    """
    try:
        # Create TaskManager instance
        manager = TaskManager()

        # Display welcome message
        display_welcome_message()

        # Main menu loop
        while True:
            # Display menu
            display_main_menu()

            # Get user choice
            choice = get_menu_choice()

            # Route to appropriate handler
            if choice == 1:
                handle_add_task(manager)
            elif choice == 2:
                handle_view_tasks(manager)
            elif choice == 3:
                handle_update_task(manager)
            elif choice == 4:
                handle_delete_task(manager)
            elif choice == 5:
                handle_toggle_complete(manager)
            elif choice == 6:
                # Exit
                display_exit_message()
                break

    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print()  # New line after ^C
        display_exit_message()
    except Exception as e:
        # Catch any unexpected errors to prevent crashes
        print()
        display_error_message("An unexpected error occurred. Please restart the application.")
        print(f"Details: {str(e)}")


if __name__ == "__main__":
    main()
