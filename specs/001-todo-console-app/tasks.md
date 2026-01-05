# Tasks: Phase I Todo Console App

**Input**: Design documents from `specs/001-todo-console-app/`
**Prerequisites**: spec.md (required), plan.md (required)
**Branch**: `001-todo-console-app`
**Created**: 2026-01-05

## Task Format

Each task follows this structure:
- **Task ID**: Unique identifier (T-001, T-002, ...)
- **Title**: Brief description of the task
- **Description**: What needs to be done
- **Preconditions**: What must exist before starting
- **Expected Outcome**: What should exist after completion
- **Files**: Modules to create or modify
- **References**: Sections from spec.md or plan.md

## Implementation Rules

1. **Sequential Order**: Tasks MUST be implemented in order (T-001 → T-002 → T-003...)
2. **Task ID Comments**: Each task ID MUST be referenced in code comments where implemented
3. **No Skip**: Cannot skip tasks or implement out of order
4. **Atomic**: Each task should be independently testable
5. **Constitution**: All tasks must follow constitution principles

---

## Phase 1: Project Setup

### T-001: Create Project Directory Structure

**Description**: Set up the basic project folder structure for the Todo Console App according to the plan architecture.

**Preconditions**: None (first task)

**Expected Outcome**:
- Project root directory exists with proper structure
- All necessary directories created
- `__init__.py` files in place for Python package structure

**Files**:
- Create: `src/` directory
- Create: `src/__init__.py` (empty file)
- Create: `.gitignore` (if using git)

**References**:
- Plan Section 6: Module / File Structure
- Constitution: Code Structure Requirements

---

### T-002: Create Task Data Model

**Description**: Implement the Task entity as a dataclass with all required fields, type hints, and default values. This is the core data structure for the application.

**Preconditions**:
- T-001 completed (src/ directory exists)

**Expected Outcome**:
- `task.py` module exists with Task dataclass
- All fields defined: id (int), title (str), description (str), completed (bool)
- Type hints present for all fields
- Default values set appropriately (description="", completed=False)
- No business logic in this module (pure data structure)

**Files**:
- Create: `src/task.py`

**References**:
- Spec: Key Entities (Task definition)
- Plan Section 3: Data Model
- Plan Section 6: Module / File Structure (task.py responsibilities)

**Implementation Notes**:
```python
# T-002: Task Data Model
# Reference: spec.md Key Entities, plan.md Section 3
```

---

## Phase 2: Business Logic Layer

### T-003: Create TaskManager Class Structure

**Description**: Create the TaskManager class with initialization method, internal storage dictionary, and ID counter. No operations yet, just the skeleton.

**Preconditions**:
- T-002 completed (Task model exists)

**Expected Outcome**:
- `task_manager.py` module exists
- TaskManager class defined
- `__init__` method initializes empty task dictionary
- `__init__` method initializes ID counter to 1
- Private attributes for storage: `_tasks: dict[int, Task]`
- Private attribute for counter: `_next_id: int`

**Files**:
- Create: `src/task_manager.py`

**References**:
- Plan Section 4: In-Memory Storage Design
- Plan Section 6: Module / File Structure (task_manager.py responsibilities)

**Implementation Notes**:
```python
# T-003: TaskManager Class Structure
# Reference: plan.md Section 4 (In-Memory Storage Design)
```

---

### T-004: Implement Add Task Operation

**Description**: Implement the `add_task` method in TaskManager to create and store new tasks with validation.

**Preconditions**:
- T-003 completed (TaskManager class structure exists)

**Expected Outcome**:
- `add_task(title: str, description: str = "") -> tuple[bool, int | str]` method exists
- Validates title: non-empty after strip, ≤500 characters
- Validates description: ≤500 characters
- Checks capacity limit: current count < 1000
- Creates Task object with auto-incremented ID
- Stores task in dictionary
- Increments ID counter
- Returns (True, task_id) on success or (False, error_message) on failure

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Spec FR-001, FR-002, FR-003, FR-004, FR-014, FR-015
- Spec User Story 1: Add New Task
- Plan Section 4: In-Memory Storage Design (Add Task operation)

**Implementation Notes**:
```python
# T-004: Add Task Operation
# Reference: spec.md FR-001 to FR-004, plan.md Section 4
```

---

### T-005: Implement Get Task Operation

**Description**: Implement the `get_task` method to retrieve a single task by ID.

**Preconditions**:
- T-004 completed (add_task method exists)

**Expected Outcome**:
- `get_task(task_id: int) -> Task | None` method exists
- Checks if ID exists in dictionary
- Returns Task object if found
- Returns None if not found
- No exceptions raised for invalid IDs

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Plan Section 4: In-Memory Storage Design (Retrieve Task operation)

**Implementation Notes**:
```python
# T-005: Get Task Operation
# Reference: plan.md Section 4 (Retrieve Task)
```

---

### T-006: Implement Get All Tasks Operation

**Description**: Implement the `get_all_tasks` method to retrieve all tasks as a list.

**Preconditions**:
- T-005 completed (get_task method exists)

**Expected Outcome**:
- `get_all_tasks() -> list[Task]` method exists
- Returns list of all Task objects
- Returns empty list if no tasks exist
- Preserves task order (sorted by ID for consistent display)

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Spec User Story 2: View All Tasks
- Plan Section 4: In-Memory Storage Design (Retrieve All Tasks)

**Implementation Notes**:
```python
# T-006: Get All Tasks Operation
# Reference: spec.md US2, plan.md Section 4
```

---

### T-007: Implement Update Task Operation

**Description**: Implement the `update_task` method to modify existing task title and/or description with partial update support.

**Preconditions**:
- T-006 completed (get_all_tasks method exists)

**Expected Outcome**:
- `update_task(task_id: int, title: str | None, description: str | None) -> tuple[bool, str]` method exists
- Validates ID exists
- If title provided: validates non-empty, ≤500 chars, updates title
- If title None: keeps existing title
- If description provided: validates ≤500 chars, updates description
- If description None: keeps existing description
- Preserves completed status
- Returns (True, "success") or (False, error_message)

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Spec FR-016, User Story 4: Update Task
- Plan Section 4: In-Memory Storage Design (Update Task operation)

**Implementation Notes**:
```python
# T-007: Update Task Operation
# Reference: spec.md FR-016, US4, plan.md Section 4
```

---

### T-008: Implement Delete Task Operation

**Description**: Implement the `delete_task` method to remove a task from storage.

**Preconditions**:
- T-007 completed (update_task method exists)

**Expected Outcome**:
- `delete_task(task_id: int) -> tuple[bool, str]` method exists
- Validates ID exists
- Removes task from dictionary
- Returns (True, "success") or (False, error_message)
- Note: Confirmation dialog handled in CLI layer, not here

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Spec User Story 5: Delete Task
- Plan Section 4: In-Memory Storage Design (Delete Task operation)

**Implementation Notes**:
```python
# T-008: Delete Task Operation
# Reference: spec.md US5, plan.md Section 4
```

---

### T-009: Implement Toggle Complete Operation

**Description**: Implement the `toggle_complete` method to flip a task's completion status.

**Preconditions**:
- T-008 completed (delete_task method exists)

**Expected Outcome**:
- `toggle_complete(task_id: int) -> tuple[bool, bool | str]` method exists
- Validates ID exists
- Retrieves task and inverts completed status
- Updates task in storage
- Returns (True, new_status) or (False, error_message)

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Spec FR-010, User Story 3: Mark Task Complete/Incomplete
- Plan Section 4: In-Memory Storage Design (Toggle Completion operation)

**Implementation Notes**:
```python
# T-009: Toggle Complete Operation
# Reference: spec.md FR-010, US3, plan.md Section 4
```

---

### T-010: Implement Get Task Count Helper

**Description**: Add helper method to get the current number of tasks (useful for capacity checks and display).

**Preconditions**:
- T-009 completed (toggle_complete method exists)

**Expected Outcome**:
- `get_task_count() -> int` method exists
- Returns count of tasks in storage
- Used for capacity limit checks and stats display

**Files**:
- Modify: `src/task_manager.py`

**References**:
- Plan Section 4: In-Memory Storage Design
- Plan Section 6: Module / File Structure (task_manager.py)

**Implementation Notes**:
```python
# T-010: Get Task Count Helper
# Reference: plan.md Section 4
```

---

## Phase 3: User Interface Layer

### T-011: Create CLI Module Structure

**Description**: Create the CLI module with basic structure and placeholder functions for all required UI operations.

**Preconditions**:
- T-010 completed (TaskManager complete)

**Expected Outcome**:
- `cli.py` module exists
- Import statements for Task model
- Function stubs for all CLI operations (to be implemented in subsequent tasks)
- Type hints for all function signatures

**Files**:
- Create: `src/cli.py`

**References**:
- Plan Section 5: CLI Flow
- Plan Section 6: Module / File Structure (cli.py responsibilities)

**Implementation Notes**:
```python
# T-011: CLI Module Structure
# Reference: plan.md Section 5 (CLI Flow)
```

---

### T-012: Implement Display Welcome Message

**Description**: Implement the function to display the startup welcome message with data loss warning.

**Preconditions**:
- T-011 completed (CLI module structure exists)

**Expected Outcome**:
- `display_welcome_message() -> None` function implemented
- Displays formatted welcome message
- Includes "Phase I: In-memory storage only" notice
- Includes "Data will be lost on exit" warning
- Uses box drawing or separator lines for visual appeal

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec Risk-001 mitigation
- Plan Section 5: CLI Flow (Application Startup)

**Implementation Notes**:
```python
# T-012: Display Welcome Message
# Reference: spec.md Risk-001, plan.md Section 5
```

---

### T-013: Implement Display Main Menu

**Description**: Implement the function to display the main menu with all operation choices.

**Preconditions**:
- T-012 completed (welcome message function exists)

**Expected Outcome**:
- `display_main_menu() -> None` function implemented
- Displays menu title with separators
- Lists all 6 options: Add, View, Update, Delete, Toggle, Exit
- Formatted with proper alignment and visual hierarchy
- Includes input prompt

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec FR-006
- Plan Section 5: CLI Flow (Main Menu Loop)

**Implementation Notes**:
```python
# T-013: Display Main Menu
# Reference: spec.md FR-006, plan.md Section 5
```

---

### T-014: Implement Get Menu Choice with Validation

**Description**: Implement function to capture and validate menu selection input (1-6).

**Preconditions**:
- T-013 completed (main menu display exists)

**Expected Outcome**:
- `get_menu_choice() -> int` function implemented
- Captures user input
- Validates numeric input
- Validates range 1-6
- Displays error for invalid input
- Re-prompts until valid input received
- Returns validated menu choice as integer

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec FR-012
- Plan Section 5: CLI Flow (Menu Selection Validation)
- Plan Section 7: Error Handling Strategy (Invalid Menu Choice)

**Implementation Notes**:
```python
# T-014: Get Menu Choice with Validation
# Reference: spec.md FR-012, plan.md Section 5, Section 7
```

---

### T-015: Implement Get Task ID Input with Validation

**Description**: Implement function to capture and validate task ID input.

**Preconditions**:
- T-014 completed (menu choice validation exists)

**Expected Outcome**:
- `get_task_id_input(prompt: str = "Enter task ID: ") -> int | None` function implemented
- Captures user input with custom prompt
- Validates numeric input using `str.isdigit()`
- Returns integer ID if valid
- Returns None and displays error if invalid
- Does not re-prompt (returns to menu on error)

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec FR-013
- Plan Section 5: CLI Flow (Task ID Input Validation)
- Plan Section 7: Error Handling Strategy (Invalid Task ID)

**Implementation Notes**:
```python
# T-015: Get Task ID Input with Validation
# Reference: spec.md FR-013, plan.md Section 5, Section 7
```

---

### T-016: Implement Get Text Input with Validation

**Description**: Implement reusable function to capture and validate text input (titles and descriptions) with length limits.

**Preconditions**:
- T-015 completed (task ID validation exists)

**Expected Outcome**:
- `get_text_input(prompt: str, required: bool, max_length: int) -> str | None` function implemented
- Captures user input with custom prompt
- Strips whitespace
- Validates non-empty if required=True
- Validates length ≤ max_length
- Returns validated string or None on error
- Displays appropriate error messages
- Re-prompts on error if required=True

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec FR-003, FR-015
- Plan Section 5: CLI Flow (Text Input Validation)
- Plan Section 7: Error Handling Strategy (Empty Title, Too Long)

**Implementation Notes**:
```python
# T-016: Get Text Input with Validation
# Reference: spec.md FR-003, FR-015, plan.md Section 5, Section 7
```

---

### T-017: Implement Get Confirmation Input

**Description**: Implement function to get yes/no confirmation from user (for delete operation).

**Preconditions**:
- T-016 completed (text input validation exists)

**Expected Outcome**:
- `get_confirmation(message: str) -> bool` function implemented
- Displays confirmation message
- Captures input
- Validates 'y', 'yes', 'n', 'no' (case insensitive)
- Re-prompts on invalid input
- Returns True for yes, False for no

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec FR-009
- Plan Section 5: CLI Flow (Confirmation Input Validation)
- Plan Section 7: Error Handling Strategy (Invalid Confirmation)

**Implementation Notes**:
```python
# T-017: Get Confirmation Input
# Reference: spec.md FR-009, plan.md Section 5, Section 7
```

---

### T-018: Implement Display Task List

**Description**: Implement function to format and display all tasks with proper formatting, completion indicators, and empty state handling.

**Preconditions**:
- T-017 completed (confirmation input exists)

**Expected Outcome**:
- `display_task_list(tasks: list[Task]) -> None` function implemented
- Handles empty list: displays "No tasks available"
- For each task: displays ID, [X] or [ ], title
- Shows description on next line (indented) if present
- Displays summary statistics: Total / Completed / Pending
- Formatted with separators and visual hierarchy

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec FR-011, User Story 2
- Plan Section 5: CLI Flow (View Tasks workflow)

**Implementation Notes**:
```python
# T-018: Display Task List
# Reference: spec.md FR-011, US2, plan.md Section 5
```

---

### T-019: Implement Display Success Message

**Description**: Implement function to display success messages with consistent formatting.

**Preconditions**:
- T-018 completed (task list display exists)

**Expected Outcome**:
- `display_success_message(message: str) -> None` function implemented
- Displays message with success indicator (✓ or [SUCCESS])
- Consistent formatting across all success messages

**Files**:
- Modify: `src/cli.py`

**References**:
- Plan Section 5: CLI Flow (operation workflows)

**Implementation Notes**:
```python
# T-019: Display Success Message
# Reference: plan.md Section 5
```

---

### T-020: Implement Display Error Message

**Description**: Implement function to display error messages with consistent formatting and "Error: " prefix.

**Preconditions**:
- T-019 completed (success message function exists)

**Expected Outcome**:
- `display_error_message(message: str) -> None` function implemented
- Ensures message starts with "Error: " prefix
- Consistent formatting across all error messages

**Files**:
- Modify: `src/cli.py`

**References**:
- Spec SC-006
- Plan Section 7: Error Handling Strategy (Error Message Standards)
- Constitution: Error Messages Format

**Implementation Notes**:
```python
# T-020: Display Error Message
# Reference: spec.md SC-006, plan.md Section 7, constitution.md
```

---

## Phase 4: Application Control Layer

### T-021: Create Main Module Structure

**Description**: Create the main.py module with imports and basic structure.

**Preconditions**:
- T-020 completed (CLI layer complete)

**Expected Outcome**:
- `main.py` module exists
- Import statements for TaskManager, Task, and CLI functions
- Type hints imported
- Function stubs for operation handlers

**Files**:
- Create: `src/main.py`

**References**:
- Plan Section 2: Architecture (Application Control Flow)
- Plan Section 6: Module / File Structure (main.py responsibilities)

**Implementation Notes**:
```python
# T-021: Main Module Structure
# Reference: plan.md Section 2, Section 6
```

---

### T-022: Implement Handle Add Task

**Description**: Implement the workflow handler for adding a new task.

**Preconditions**:
- T-021 completed (main module structure exists)

**Expected Outcome**:
- `handle_add_task(manager: TaskManager) -> None` function implemented
- Prompts for title using CLI function
- Prompts for description using CLI function
- Calls manager.add_task()
- Displays success message with task ID or error message
- Returns to main menu

**Files**:
- Modify: `src/main.py`

**References**:
- Spec User Story 1: Add New Task
- Plan Section 5: CLI Flow (Add Task workflow)

**Implementation Notes**:
```python
# T-022: Handle Add Task
# Reference: spec.md US1, plan.md Section 5
```

---

### T-023: Implement Handle View Tasks

**Description**: Implement the workflow handler for viewing all tasks.

**Preconditions**:
- T-022 completed (handle_add_task exists)

**Expected Outcome**:
- `handle_view_tasks(manager: TaskManager) -> None` function implemented
- Calls manager.get_all_tasks()
- Calls CLI display_task_list() with results
- Returns to main menu

**Files**:
- Modify: `src/main.py`

**References**:
- Spec User Story 2: View All Tasks
- Plan Section 5: CLI Flow (View Tasks workflow)

**Implementation Notes**:
```python
# T-023: Handle View Tasks
# Reference: spec.md US2, plan.md Section 5
```

---

### T-024: Implement Handle Update Task

**Description**: Implement the workflow handler for updating an existing task.

**Preconditions**:
- T-023 completed (handle_view_tasks exists)

**Expected Outcome**:
- `handle_update_task(manager: TaskManager) -> None` function implemented
- Prompts for task ID using CLI function
- If ID invalid, displays error and returns to menu
- Retrieves existing task to show current values
- Prompts for new title (optional, shows current)
- Prompts for new description (optional, shows current)
- Calls manager.update_task()
- Displays success or error message
- Returns to main menu

**Files**:
- Modify: `src/main.py`

**References**:
- Spec User Story 4: Update Task
- Plan Section 5: CLI Flow (Update Task workflow)

**Implementation Notes**:
```python
# T-024: Handle Update Task
# Reference: spec.md US4, plan.md Section 5
```

---

### T-025: Implement Handle Delete Task

**Description**: Implement the workflow handler for deleting a task with confirmation.

**Preconditions**:
- T-024 completed (handle_update_task exists)

**Expected Outcome**:
- `handle_delete_task(manager: TaskManager) -> None` function implemented
- Prompts for task ID using CLI function
- If ID invalid, displays error and returns to menu
- Retrieves task to show title in confirmation
- Prompts for confirmation using CLI function
- If confirmed: calls manager.delete_task(), displays success
- If not confirmed: displays cancellation message
- Returns to main menu

**Files**:
- Modify: `src/main.py`

**References**:
- Spec FR-009, User Story 5: Delete Task
- Plan Section 5: CLI Flow (Delete Task workflow)

**Implementation Notes**:
```python
# T-025: Handle Delete Task
# Reference: spec.md FR-009, US5, plan.md Section 5
```

---

### T-026: Implement Handle Toggle Complete

**Description**: Implement the workflow handler for toggling task completion status.

**Preconditions**:
- T-025 completed (handle_delete_task exists)

**Expected Outcome**:
- `handle_toggle_complete(manager: TaskManager) -> None` function implemented
- Prompts for task ID using CLI function
- If ID invalid, displays error and returns to menu
- Calls manager.toggle_complete()
- Displays success message with new status ("complete" or "incomplete")
- Returns to main menu

**Files**:
- Modify: `src/main.py`

**References**:
- Spec User Story 3: Mark Task Complete/Incomplete
- Plan Section 5: CLI Flow (Mark Complete workflow)

**Implementation Notes**:
```python
# T-026: Handle Toggle Complete
# Reference: spec.md US3, plan.md Section 5
```

---

### T-027: Implement Main Application Loop

**Description**: Implement the main() function with application lifecycle, menu loop, and operation routing.

**Preconditions**:
- T-026 completed (all operation handlers exist)

**Expected Outcome**:
- `main() -> None` function implemented
- Creates TaskManager instance
- Displays welcome message
- Enters menu loop:
  - Display menu
  - Get user choice
  - Route to appropriate handler based on choice
  - Continue until exit selected (choice 6)
- Displays exit message
- Handles KeyboardInterrupt (Ctrl+C) gracefully
- Entry point guard: `if __name__ == "__main__": main()`

**Files**:
- Modify: `src/main.py`

**References**:
- Plan Section 2: Architecture (Application Control Flow)
- Plan Section 5: CLI Flow (Main Menu Loop, Exit Behavior)
- Plan Section 7: Error Handling Strategy (Main Loop exception handling)

**Implementation Notes**:
```python
# T-027: Main Application Loop
# Reference: plan.md Section 2, Section 5, Section 7
```

---

### T-028: Implement Display Exit Message

**Description**: Add function to display exit message with data loss reminder.

**Preconditions**:
- T-027 completed (main loop exists)

**Expected Outcome**:
- `display_exit_message() -> None` function in cli.py
- Displays thank you message
- Reminds user data will be lost
- Displays goodbye message

**Files**:
- Modify: `src/cli.py`

**References**:
- Plan Section 5: CLI Flow (Exit Behavior)

**Implementation Notes**:
```python
# T-028: Display Exit Message
# Reference: plan.md Section 5 (Exit Behavior)
```

---

### T-029: Update Main Loop to Use Exit Message

**Description**: Update the main() function to call the exit message function.

**Preconditions**:
- T-028 completed (exit message function exists)

**Expected Outcome**:
- main() function calls display_exit_message() before exiting
- Exit message displayed both on normal exit (option 6) and Ctrl+C

**Files**:
- Modify: `src/main.py`

**References**:
- Plan Section 5: CLI Flow (Exit Behavior)

**Implementation Notes**:
```python
# T-029: Update Main Loop to Use Exit Message
# Reference: plan.md Section 5
```

---

## Phase 5: Launcher and Testing

### T-030: Create Root Launcher Script

**Description**: Create convenience launcher script in project root for easy execution.

**Preconditions**:
- T-029 completed (main application complete)

**Expected Outcome**:
- `todo_app.py` file exists in project root
- Imports and calls main() from src.main
- Shebang line for Unix systems: `#!/usr/bin/env python3`
- Allows running: `python todo_app.py`

**Files**:
- Create: `todo_app.py` (in project root, not in src/)

**References**:
- Plan Section 6: Module / File Structure (todo_app.py launcher)

**Implementation Notes**:
```python
# T-030: Root Launcher Script
# Reference: plan.md Section 6
```

---

### T-031: Manual Testing - Add Task

**Description**: Manually test the Add Task functionality with various inputs.

**Preconditions**:
- T-030 completed (launcher exists, app runnable)

**Expected Outcome**:
- Can add task with title and description
- Can add task with title only (skip description)
- Empty title shows error and re-prompts
- Title >500 chars shows error
- Description >500 chars shows error
- Success message shows task ID
- Task appears in View Tasks list

**Files**:
- No code changes (testing only)

**References**:
- Spec User Story 1: Add New Task (all acceptance scenarios)

**Implementation Notes**:
Document test results. Fix any bugs discovered.

---

### T-032: Manual Testing - View Tasks

**Description**: Manually test the View Tasks functionality.

**Preconditions**:
- T-031 completed (add task tested)

**Expected Outcome**:
- Empty list shows "No tasks available"
- Tasks display with correct format: ID, [X] or [ ], title, description
- Multiple tasks display correctly
- Completion indicators correct ([X] for complete, [ ] for incomplete)
- Statistics shown (Total, Completed, Pending)

**Files**:
- No code changes (testing only)

**References**:
- Spec User Story 2: View All Tasks (all acceptance scenarios)

**Implementation Notes**:
Document test results. Fix any bugs discovered.

---

### T-033: Manual Testing - Toggle Complete

**Description**: Manually test the Mark Complete/Incomplete functionality.

**Preconditions**:
- T-032 completed (view tasks tested)

**Expected Outcome**:
- Can toggle incomplete task to complete
- Can toggle complete task back to incomplete
- Status change reflects immediately in View Tasks
- Invalid task ID shows error
- Non-numeric input shows error

**Files**:
- No code changes (testing only)

**References**:
- Spec User Story 3: Mark Task Complete/Incomplete (all acceptance scenarios)

**Implementation Notes**:
Document test results. Fix any bugs discovered.

---

### T-034: Manual Testing - Update Task

**Description**: Manually test the Update Task functionality.

**Preconditions**:
- T-033 completed (toggle complete tested)

**Expected Outcome**:
- Can update title only (description preserved)
- Can update description only (title preserved)
- Can update both title and description
- Can skip both (no changes made)
- Empty title shows error
- Invalid task ID shows error
- Title/description >500 chars shows error

**Files**:
- No code changes (testing only)

**References**:
- Spec User Story 4: Update Task (all acceptance scenarios)

**Implementation Notes**:
Document test results. Fix any bugs discovered.

---

### T-035: Manual Testing - Delete Task

**Description**: Manually test the Delete Task functionality.

**Preconditions**:
- T-034 completed (update task tested)

**Expected Outcome**:
- Confirmation prompt appears before deletion
- Confirming (y/yes) deletes task
- Declining (n/no) cancels deletion
- Deleted task no longer appears in View Tasks
- Invalid task ID shows error
- Non-numeric input shows error

**Files**:
- No code changes (testing only)

**References**:
- Spec User Story 5: Delete Task (all acceptance scenarios)

**Implementation Notes**:
Document test results. Fix any bugs discovered.

---

### T-036: Manual Testing - Error Handling

**Description**: Test all error handling scenarios to ensure graceful degradation and no crashes.

**Preconditions**:
- T-035 completed (delete task tested)

**Expected Outcome**:
- Invalid menu choices show error and re-prompt
- Empty inputs handled appropriately
- Whitespace-only inputs handled appropriately
- Special characters in title/description accepted
- Unicode characters handled correctly
- Ctrl+C exits gracefully with exit message
- No unhandled exceptions or stack traces shown to user

**Files**:
- No code changes (testing only)

**References**:
- Spec SC-005, SC-006
- Plan Section 7: Error Handling Strategy (all scenarios)

**Implementation Notes**:
Document test results. Fix any bugs discovered.

---

### T-037: Manual Testing - Capacity Limits

**Description**: Test capacity limit enforcement (1000 tasks maximum).

**Preconditions**:
- T-036 completed (error handling tested)

**Expected Outcome**:
- Can create up to 1000 tasks
- Attempting to create 1001st task shows error
- Error message mentions limit and suggests deleting tasks
- Application continues to function normally at capacity

**Files**:
- No code changes (testing only)

**References**:
- Spec FR-014
- Plan Section 7: Error Handling Strategy (Task Limit Reached)

**Implementation Notes**:
Document test results. May need to write a script to create many tasks for testing.

---

### T-038: Manual Testing - Performance

**Description**: Verify performance requirements are met.

**Preconditions**:
- T-037 completed (capacity limits tested)

**Expected Outcome**:
- Startup completes in <1 second
- All operations complete in <100ms with 1000 tasks
- No noticeable lag in menu interactions
- Memory usage stays under 50MB

**Files**:
- No code changes (testing only)

**References**:
- Spec SC-004, SC-007
- Spec CONS-007, CONS-008

**Implementation Notes**:
May use time.time() to measure operation durations. May use memory profiler for memory checks.

---

### T-039: Manual Testing - Complete User Workflow

**Description**: Test the complete primary workflow from spec success criteria.

**Preconditions**:
- T-038 completed (performance tested)

**Expected Outcome**:
- Can complete workflow on first attempt: Add task → View tasks → Mark complete → View updated list
- All operations intuitive and clear
- Workflow completes in <30 seconds
- No confusion or errors

**Files**:
- No code changes (testing only)

**References**:
- Spec SC-003: Primary workflow completion

**Implementation Notes**:
Document test results. This validates overall UX.

---

### T-040: Create README Documentation

**Description**: Create a README file with usage instructions, requirements, and examples.

**Preconditions**:
- T-039 completed (all testing done)

**Expected Outcome**:
- `README.md` file exists in project root
- Includes: Project description, requirements (Python 3.13+), installation, usage instructions, features list, limitations (Phase I scope)
- Clear examples of how to run the application
- Mentions data loss on exit

**Files**:
- Create: `README.md` (in project root)

**References**:
- Spec: Overall feature description
- Plan: System Overview

**Implementation Notes**:
```markdown
# T-040: README Documentation
# Reference: spec.md (full spec), plan.md Section 1
```

---

## Task Summary

**Total Tasks**: 40
**Phases**: 5
- Phase 1: Project Setup (2 tasks)
- Phase 2: Business Logic (8 tasks)
- Phase 3: User Interface (10 tasks)
- Phase 4: Application Control (9 tasks)
- Phase 5: Launcher and Testing (11 tasks)

## Implementation Order

Tasks MUST be implemented in sequential order: T-001 → T-002 → ... → T-040

## Task Completion Checklist

After completing each task:
- [ ] Task ID referenced in code comments
- [ ] Type hints present for all functions
- [ ] Code follows constitution guidelines (naming, structure, length)
- [ ] No implementation beyond task scope
- [ ] Ready for next task to build upon

## Notes

- All tasks derived strictly from spec.md and plan.md
- No features added beyond specification
- No code for future phases (persistence, web, auth, etc.)
- Testing tasks (T-031 to T-039) validate implementation against spec acceptance criteria
- Each task is atomic and independently completable
- Task dependencies clearly specified in preconditions
