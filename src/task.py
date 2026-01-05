"""
T-002: Task Data Model
Reference: spec.md Key Entities, plan.md Section 3

Pure data structure representing a single todo item.
No business logic - just field definitions with types and defaults.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique auto-incremented integer identifier starting from 1
        title: Non-empty task title (required, max 500 characters)
        description: Optional additional context (max 500 characters)
        completed: Completion status (False = incomplete, True = complete)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
