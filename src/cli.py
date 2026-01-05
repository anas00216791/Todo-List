"""
T-011 to T-020, T-028: CLI User Interface Layer
Reference: plan.md Section 5 (CLI Flow), Section 7 (Error Handling)

Handles all console input/output operations.
Displays menus, prompts, and formatted output.
Validates user input at the boundary.
No business logic - purely presentation and input handling.
"""

from src.task import Task


def display_welcome_message() -> None:
    """
    T-012: Display Welcome Message
    Reference: spec.md Risk-001, plan.md Section 5

    Display startup message with data loss warning.
    """
    print()
    print("+" + "=" * 54 + "+")
    print("|" + "   Phase I Todo Console Application".center(54) + "|")
    print("|" + "   In-memory storage only".center(54) + "|")
    print("|" + "   Data will be lost on exit".center(54) + "|")
    print("+" + "=" * 54 + "+")
    print()


def display_main_menu() -> None:
    """
    T-013: Display Main Menu
    Reference: spec.md FR-006, plan.md Section 5

    Display the main menu with all operation choices.
    """
    print()
    print("=" * 56)
    print("          TODO APP - MAIN MENU".center(56))
    print("=" * 56)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("=" * 56)


def get_menu_choice() -> int:
    """
    T-014: Get Menu Choice with Validation
    Reference: spec.md FR-012, plan.md Section 5, Section 7

    Capture and validate menu selection (1-6).
    Re-prompts until valid input received.

    Returns:
        Valid menu choice (1-6)
    """
    while True:
        choice = input("Enter your choice (1-6): ").strip()

        if not choice.isdigit():
            display_error_message("Please enter a number between 1 and 6")
            continue

        choice_num = int(choice)
        if choice_num < 1 or choice_num > 6:
            display_error_message("Please enter a number between 1 and 6")
            continue

        return choice_num


def get_task_id_input(prompt: str = "Enter task ID: ") -> int | None:
    """
    T-015: Get Task ID Input with Validation
    Reference: spec.md FR-013, plan.md Section 5, Section 7

    Capture and validate task ID input.
    Does not re-prompt - returns None on error.

    Args:
        prompt: Custom prompt string

    Returns:
        Integer task ID if valid, None if invalid
    """
    task_id = input(prompt).strip()

    if not task_id.isdigit():
        display_error_message("Task ID must be a number")
        return None

    return int(task_id)


def get_text_input(prompt: str, required: bool, max_length: int) -> str | None:
    """
    T-016: Get Text Input with Validation
    Reference: spec.md FR-003, FR-015, plan.md Section 5, Section 7

    Capture and validate text input with length limits.
    Re-prompts on error if required=True.

    Args:
        prompt: Prompt string to display
        required: Whether input is required (non-empty)
        max_length: Maximum character length

    Returns:
        Validated string or None on error (if not required)
    """
    while True:
        text = input(prompt).strip()

        # Check if empty when required
        if required and not text:
            display_error_message("This field cannot be empty")
            continue  # Re-prompt for required fields

        # Check length
        if len(text) > max_length:
            display_error_message(
                f"Input cannot exceed {max_length} characters (you entered {len(text)})"
            )
            if required:
                continue  # Re-prompt for required fields
            else:
                return None  # Return None for optional fields

        return text


def get_confirmation(message: str) -> bool:
    """
    T-017: Get Confirmation Input
    Reference: spec.md FR-009, plan.md Section 5, Section 7

    Get yes/no confirmation from user.
    Re-prompts until valid input received.

    Args:
        message: Confirmation message to display

    Returns:
        True for yes, False for no
    """
    while True:
        print(message)
        response = input("Confirm (y/n): ").strip().lower()

        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            display_error_message("Please enter 'y' for yes or 'n' for no")


def display_task_list(tasks: list[Task]) -> None:
    """
    T-018: Display Task List
    Reference: spec.md FR-011, US2, plan.md Section 5

    Format and display all tasks with proper formatting.
    Handles empty list with appropriate message.

    Args:
        tasks: List of Task objects to display
    """
    print()
    print("=" * 56)
    print("              YOUR TASKS".center(56))
    print("=" * 56)

    if not tasks:
        print("No tasks available.")
    else:
        for task in tasks:
            # Completion indicator
            status = "[X]" if task.completed else "[ ]"

            # Display ID, status, and title
            print(f"ID: {task.id} {status} {task.title}")

            # Display description if present
            if task.description:
                print(f"    Description: {task.description}")
            else:
                print("    Description: (none)")

            print()  # Blank line between tasks

        # Summary statistics
        total = len(tasks)
        completed = sum(1 for task in tasks if task.completed)
        pending = total - completed

        print(f"Total tasks: {total} | Completed: {completed} | Pending: {pending}")

    print("=" * 56)


def display_success_message(message: str) -> None:
    """
    T-019: Display Success Message
    Reference: plan.md Section 5

    Display success message with consistent formatting.

    Args:
        message: Success message to display
    """
    print(f"✓ {message}")


def display_error_message(message: str) -> None:
    """
    T-020: Display Error Message
    Reference: spec.md SC-006, plan.md Section 7, constitution.md

    Display error message with "Error: " prefix and consistent formatting.

    Args:
        message: Error message to display (will add "Error: " prefix if not present)
    """
    if not message.startswith("Error: "):
        message = f"Error: {message}"
    print(message)


def display_exit_message() -> None:
    """
    T-028: Display Exit Message
    Reference: plan.md Section 5 (Exit Behavior)

    Display exit message with data loss reminder.
    """
    print()
    print("Thank you for using Todo App!")
    print("All data will be lost.")
    print("Goodbye!")
    print()
