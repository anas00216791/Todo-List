"""
T-003 to T-010: TaskManager Business Logic Layer
Reference: plan.md Section 4 (In-Memory Storage Design)

Manages the in-memory collection of tasks.
Handles all CRUD operations with validation and business rules enforcement.
No I/O operations - purely functional.
"""

from src.task import Task


class TaskManager:
    """
    Manages in-memory task storage and operations.

    Uses dictionary for O(1) lookup/insert/delete performance.
    Maintains auto-incrementing ID counter.
    """

    def __init__(self) -> None:
        """
        T-003: TaskManager Class Structure
        Reference: plan.md Section 4

        Initialize empty task storage and ID counter.
        """
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> tuple[bool, int | str]:
        """
        T-004: Add Task Operation
        Reference: spec.md FR-001 to FR-004, plan.md Section 4

        Create and store a new task with validation.

        Args:
            title: Task title (required, non-empty after strip, ≤500 chars)
            description: Optional task description (≤500 chars)

        Returns:
            Tuple of (success, task_id) or (False, error_message)
        """
        # Validate title: non-empty after strip
        title_stripped = title.strip()
        if not title_stripped:
            return (False, "Task title cannot be empty")

        # Validate title length
        if len(title_stripped) > 500:
            return (False, f"Title cannot exceed 500 characters (you entered {len(title_stripped)})")

        # Validate description length
        if len(description) > 500:
            return (False, f"Description cannot exceed 500 characters (you entered {len(description)})")

        # Check capacity limit (FR-014: maximum 1000 tasks)
        if len(self._tasks) >= 1000:
            return (False, "Maximum task limit (1000) reached. Delete tasks to add more.")

        # Create task with auto-incremented ID
        task = Task(
            id=self._next_id,
            title=title_stripped,
            description=description.strip(),
            completed=False
        )

        # Store task
        self._tasks[self._next_id] = task

        # Increment ID counter
        task_id = self._next_id
        self._next_id += 1

        return (True, task_id)

    def get_task(self, task_id: int) -> Task | None:
        """
        T-005: Get Task Operation
        Reference: plan.md Section 4 (Retrieve Task)

        Retrieve a single task by ID.

        Args:
            task_id: The task ID to retrieve

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """
        T-006: Get All Tasks Operation
        Reference: spec.md US2, plan.md Section 4

        Retrieve all tasks as a list, sorted by ID.

        Returns:
            List of all Task objects (sorted by ID for consistent display)
        """
        return sorted(self._tasks.values(), key=lambda task: task.id)

    def update_task(self, task_id: int, title: str | None, description: str | None) -> tuple[bool, str]:
        """
        T-007: Update Task Operation
        Reference: spec.md FR-016, US4, plan.md Section 4

        Update existing task title and/or description with partial update support.

        Args:
            task_id: The task ID to update
            title: New title (None to keep existing)
            description: New description (None to keep existing)

        Returns:
            Tuple of (success, message)
        """
        # Validate ID exists
        if task_id not in self._tasks:
            return (False, f"Task ID {task_id} not found")

        existing_task = self._tasks[task_id]

        # Determine new title (validate if provided)
        if title is not None:
            title_stripped = title.strip()
            if not title_stripped:
                return (False, "Task title cannot be empty")
            if len(title_stripped) > 500:
                return (False, f"Title cannot exceed 500 characters (you entered {len(title_stripped)})")
            new_title = title_stripped
        else:
            new_title = existing_task.title

        # Determine new description (validate if provided)
        if description is not None:
            if len(description) > 500:
                return (False, f"Description cannot exceed 500 characters (you entered {len(description)})")
            new_description = description.strip()
        else:
            new_description = existing_task.description

        # Create updated task (preserving ID and completed status)
        updated_task = Task(
            id=existing_task.id,
            title=new_title,
            description=new_description,
            completed=existing_task.completed
        )

        # Replace in storage
        self._tasks[task_id] = updated_task

        return (True, "success")

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        """
        T-008: Delete Task Operation
        Reference: spec.md US5, plan.md Section 4

        Remove a task from storage.

        Args:
            task_id: The task ID to delete

        Returns:
            Tuple of (success, message)

        Note: Confirmation dialog handled in CLI layer
        """
        # Validate ID exists
        if task_id not in self._tasks:
            return (False, f"Task ID {task_id} not found")

        # Remove from storage
        del self._tasks[task_id]

        return (True, "success")

    def toggle_complete(self, task_id: int) -> tuple[bool, bool | str]:
        """
        T-009: Toggle Complete Operation
        Reference: spec.md FR-010, US3, plan.md Section 4

        Toggle a task's completion status.

        Args:
            task_id: The task ID to toggle

        Returns:
            Tuple of (success, new_status) or (False, error_message)
        """
        # Validate ID exists
        if task_id not in self._tasks:
            return (False, f"Task ID {task_id} not found")

        existing_task = self._tasks[task_id]

        # Create updated task with inverted completed status
        updated_task = Task(
            id=existing_task.id,
            title=existing_task.title,
            description=existing_task.description,
            completed=not existing_task.completed
        )

        # Replace in storage
        self._tasks[task_id] = updated_task

        return (True, updated_task.completed)

    def get_task_count(self) -> int:
        """
        T-010: Get Task Count Helper
        Reference: plan.md Section 4

        Get the current number of tasks in storage.

        Returns:
            Count of tasks
        """
        return len(self._tasks)
