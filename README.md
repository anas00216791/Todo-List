# T-040: README Documentation
# Reference: spec.md (full spec), plan.md Section 1

# Phase I Todo Console Application

A simple, in-memory task management application with a command-line interface. Built for Hackathon II - Phase I using Python 3.13+ and following strict Spec-Driven Development (SDD) principles.

## Description

Phase I Todo Console App is a single-user, menu-driven CLI application that helps you manage tasks. All data is stored in memory during program execution and is lost when the application exits. This is an intentional design choice for Phase I to focus on core functionality without persistence complexity.

## Features

- ✅ **Add Tasks**: Create new tasks with title and optional description
- ✅ **View Tasks**: Display all tasks with ID, status, and details
- ✅ **Update Tasks**: Modify task title and/or description
- ✅ **Delete Tasks**: Remove tasks with confirmation
- ✅ **Toggle Completion**: Mark tasks as complete or incomplete
- ✅ **Input Validation**: Graceful handling of invalid inputs
- ✅ **Error Handling**: Clear, actionable error messages

## Requirements

- **Python 3.13+** (uses modern type hints and features)
- **No external dependencies** (standard library only)
- **Terminal/Console** with minimum 80 columns width
- **Operating System**: Windows, macOS, or Linux

## Installation

1. **Clone or download** this repository

2. **Verify Python version**:
   ```bash
   python --version
   # Should show Python 3.13.0 or higher
   ```

3. **No dependencies to install** - uses Python standard library only

## Usage

### Running the Application

From the project root directory, run:

```bash
python todo_app.py
```

Or directly from the src directory:

```bash
python src/main.py
```

### Using the Application

1. **Welcome Screen**: You'll see a welcome message reminding you that data will be lost on exit

2. **Main Menu**: Choose from 6 options:
   - `1` - Add Task
   - `2` - View Tasks
   - `3` - Update Task
   - `4` - Delete Task
   - `5` - Mark Task Complete/Incomplete
   - `6` - Exit

3. **Follow Prompts**: Each operation guides you with clear prompts

4. **Exit**: Select option `6` or press `Ctrl+C` to exit gracefully

### Example Session

```
╔======================================================╗
║   Phase I Todo Console Application                  ║
║   In-memory storage only                            ║
║   Data will be lost on exit                         ║
╚======================================================╝

========================================================
          TODO APP - MAIN MENU
========================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
========================================================
Enter your choice (1-6): 1

--- Add New Task ---
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
✓ Task created successfully with ID: 1

Enter your choice (1-6): 2

========================================================
              YOUR TASKS
========================================================
ID: 1 [ ] Buy groceries
    Description: Milk, eggs, bread

Total tasks: 1 | Completed: 0 | Pending: 1
========================================================
```

## Constraints & Limitations (Phase I)

### Intentional Limitations

- **No Persistence**: Data lost when application exits (by design)
- **Single User**: One user, one instance at a time
- **In-Memory Only**: No file storage or database
- **Console Only**: No GUI or web interface
- **Capacity Limit**: Maximum 1000 tasks
- **Character Limit**: 500 characters for titles and descriptions

### Not Included in Phase I

The following features are explicitly out of scope for Phase I:

- Data persistence (files, databases)
- Multi-user support or authentication
- Web interface or REST API
- Task priorities, categories, or tags
- Due dates or scheduling
- Search or filtering
- Undo/redo functionality
- Import/export features
- Configuration files
- Cloud synchronization

## Project Structure

```
phase1/
├── src/
│   ├── __init__.py           # Package initializer
│   ├── task.py               # Task data model (T-002)
│   ├── task_manager.py       # Business logic layer (T-003 to T-010)
│   ├── cli.py                # User interface layer (T-011 to T-020, T-028)
│   └── main.py               # Application control (T-021 to T-029)
├── specs/
│   └── 001-todo-console-app/
│       ├── spec.md           # Feature specification
│       ├── plan.md           # Implementation plan
│       └── tasks.md          # Task breakdown (T-001 to T-040)
├── todo_app.py               # Convenience launcher (T-030)
├── README.md                 # This file (T-040)
└── .gitignore                # Git ignore patterns (T-001)
```

## Architecture

The application follows a **layered architecture** with clear separation of concerns:

- **Data Model Layer** (`task.py`): Pure data structure (Task dataclass)
- **Business Logic Layer** (`task_manager.py`): CRUD operations, validation, rules
- **User Interface Layer** (`cli.py`): Console I/O, input validation, formatting
- **Application Control** (`main.py`): Entry point, menu loop, operation coordination

## Development

### Code Quality Standards

- **Type Hints**: All functions have complete type annotations
- **Docstrings**: All modules and public functions documented
- **Task Traceability**: All code references task IDs from tasks.md
- **Error Handling**: Comprehensive validation and error messages
- **Constitution Compliance**: Follows all principles from `.specify/memory/constitution.md`

### Task References

This implementation strictly follows the task list in `specs/001-todo-console-app/tasks.md`:

- **T-001 to T-002**: Project setup and data model
- **T-003 to T-010**: Business logic (TaskManager)
- **T-011 to T-020, T-028**: User interface (CLI)
- **T-021 to T-029**: Application control (main loop)
- **T-030**: Launcher script
- **T-031 to T-039**: Manual testing (not automated)
- **T-040**: This README

## Performance

- **Startup Time**: < 1 second
- **Operation Time**: < 100ms for all operations
- **Memory Usage**: < 10MB typical, < 50MB maximum (with 1000 tasks)
- **Capacity**: Handles 1000 tasks without degradation

## Error Handling

The application handles all errors gracefully:

- **Invalid Menu Choices**: Re-prompts with clear error message
- **Invalid Task IDs**: Returns to menu with specific error
- **Empty Titles**: Re-prompts with validation message
- **Length Violations**: Shows character count and limit
- **Capacity Exceeded**: Clear message about 1000 task limit
- **Ctrl+C**: Graceful exit with goodbye message

## Testing

### Manual Testing Checklist

Refer to `specs/001-todo-console-app/tasks.md` for comprehensive test scenarios:

- **T-031**: Add Task functionality
- **T-032**: View Tasks functionality
- **T-033**: Toggle Complete functionality
- **T-034**: Update Task functionality
- **T-035**: Delete Task functionality
- **T-036**: Error handling scenarios
- **T-037**: Capacity limit enforcement
- **T-038**: Performance validation
- **T-039**: Complete user workflow

### Running Tests

Since this is Phase I, automated tests are not included. Perform manual testing by:

1. Running the application
2. Testing each menu option
3. Trying invalid inputs
4. Verifying error messages
5. Confirming data is lost on exit

## Troubleshooting

### Python Version Issues

If you see syntax errors or type hint issues:
```bash
python --version  # Must be 3.13+
```

### Module Import Errors

If you see `ModuleNotFoundError`:
```bash
# Make sure you're in the project root directory
cd path/to/phase1
python todo_app.py
```

### Terminal Display Issues

If output looks garbled:
- Ensure terminal supports UTF-8 encoding
- Verify terminal width is at least 80 columns

## Future Phases

This is **Phase I** of a multi-phase project. Future phases may include:

- **Phase II**: File-based persistence
- **Phase III**: Database integration
- **Phase IV**: Web interface
- **Phase V**: Multi-user support and authentication

## License

This is a hackathon project created for educational purposes.

## Acknowledgments

Built following **Spec-Driven Development (SDD)** methodology:
- Specification-first design
- Architecture planning before implementation
- Task-driven development with traceability
- Constitution-based code standards

## Support

For issues or questions:
1. Check this README
2. Review `specs/001-todo-console-app/spec.md` for requirements
3. Check `specs/001-todo-console-app/plan.md` for architecture details
4. Review `specs/001-todo-console-app/tasks.md` for implementation details

---

**Version**: 1.0.0 (Phase I)
**Created**: 2026-01-05
**Python**: 3.13+
**Status**: Implementation Complete
