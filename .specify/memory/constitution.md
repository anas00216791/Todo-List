<!--
Sync Impact Report:
Version: 1.0.0 (Initial constitution)
Modified Principles: N/A (Initial creation)
Added Sections: All core principles, Development Workflow, Governance
Removed Sections: None
Templates Requiring Updates:
  ✅ spec-template.md - Aligned with constitution
  ✅ plan-template.md - Aligned with constitution
  ✅ tasks-template.md - Aligned with constitution
Follow-up TODOs: None
-->

# Phase I Todo App Constitution

## Core Principles

### I. Simplicity First
The application MUST remain simple and focused. No features beyond those explicitly specified in the requirements. Follow YAGNI (You Aren't Gonna Need It) principles strictly.

**Rationale**: This is a Phase I implementation focused on core functionality. Premature optimization or feature creep will compromise the learning objectives and maintainability.

### II. Python Standard Library Only
All implementation MUST use only Python 3.13+ standard library. No external dependencies, no pip packages, no frameworks.

**Rationale**: Demonstrates core Python proficiency without external dependencies. Ensures portability and simplifies deployment.

### III. In-Memory Storage Only
Data MUST be stored in memory only. No file I/O, no databases, no persistence across sessions.

**Rationale**: Phase I focuses on core logic and console interaction patterns. Persistence is explicitly out of scope.

### IV. Console Interface Only
All user interaction MUST occur through the console (stdin/stdout). No GUI, no web interface, no REST APIs.

**Rationale**: Maintains focus on business logic and state management without UI complexity.

### V. Graceful Error Handling
All invalid input MUST be handled gracefully without crashes. Users MUST receive clear, actionable error messages.

**Rationale**: Professional applications handle edge cases. Users should never see stack traces during normal operation.

### VI. Task-Driven Implementation
Implementation MUST follow task IDs in strict sequential order (T-001, T-002, T-003...). Each task ID MUST be referenced in code comments where implemented.

**Rationale**: Ensures traceability between requirements and implementation. Enables clear progress tracking and code review.

### VII. Testability
All functions and modules MUST be designed for testability. Pure functions where possible, clear separation of concerns, minimal side effects.

**Rationale**: While automated tests may not be part of Phase I, the code should be structured to enable future testing.

## Development Workflow

### Implementation Order
1. MUST read and understand the specification (spec.md)
2. MUST read and understand the architecture plan (plan.md)
3. MUST read the task list (tasks.md) completely before starting
4. MUST implement tasks in strict sequential order (T-001 → T-002 → T-003...)
5. MUST reference task IDs in comments for each implementation
6. MUST validate each task before moving to the next

### Code Structure Requirements
- One module per major component or concern
- Clear function and variable naming (descriptive, not abbreviated)
- Comments for complex logic only (code should be self-documenting)
- Type hints for all function signatures (Python 3.13+)
- Maximum function length: 50 lines (guideline, not hard limit)
- Maximum nesting depth: 3 levels

### Input Validation
- Validate all user input at the boundary (input functions)
- Return clear error messages for invalid input
- Never expose internal errors or stack traces to users
- Handle empty input, whitespace, special characters, out-of-range values

### Error Messages Format
- Prefix: "Error: " for all error messages
- Be specific: "Error: Task ID must be a number" not "Error: Invalid input"
- Be actionable: Tell users what they should do
- Consistent tone: Professional and helpful

## Code Quality Standards

### Naming Conventions
- Classes: PascalCase (e.g., TodoList, TaskManager)
- Functions: snake_case (e.g., add_task, display_menu)
- Constants: UPPER_SNAKE_CASE (e.g., MAX_TASKS, DEFAULT_STATUS)
- Private functions: prefix with underscore (e.g., _validate_input)

### Documentation
- Module docstrings: Brief description of module purpose
- Function docstrings: For public functions only (purpose, parameters, returns)
- Inline comments: Only for non-obvious logic
- NO TODO comments in production code

### Console Output Standards
- Clear visual hierarchy (headers, separators, indentation)
- Consistent formatting (align columns, uniform spacing)
- User-friendly language (avoid technical jargon)
- Confirmation messages for all state changes

## Security and Safety

### Input Sanitization
- No eval() or exec() with user input
- No shell command execution with user input
- Validate input length (prevent memory issues)
- Handle encoding issues gracefully

### Resource Limits
- Maximum tasks in memory: 1000 (configurable constant)
- Maximum task description length: 500 characters
- Fail gracefully if limits exceeded

## Performance Expectations

### Response Time
- All operations MUST complete in < 100ms on standard hardware
- No noticeable lag in console interactions
- Efficient data structures (appropriate for scale)

### Memory Usage
- Expected: < 10MB for typical usage (100 tasks)
- Maximum: < 50MB under stress (1000 tasks)
- No memory leaks (no persistent references to deleted tasks)

## Out of Scope (Phase I)

The following are explicitly NOT required for Phase I:

- File persistence or database storage
- Multi-user support or authentication
- Network features or APIs
- Graphical user interface
- Undo/redo functionality
- Task categories or tags (unless in spec)
- Task dependencies or subtasks (unless in spec)
- Date arithmetic or scheduling
- Export/import features
- Configuration files
- Logging framework (basic print debugging acceptable)
- Unit tests (code must be testable, but tests not required)

## Governance

### Constitution Authority
This constitution supersedes all other practices and preferences. When in doubt, refer to these principles.

### Amendment Process
1. Amendments MUST be documented with rationale
2. Version number MUST be updated according to semantic versioning:
   - MAJOR: Backward incompatible principle changes
   - MINOR: New principles or significant expansions
   - PATCH: Clarifications or wording improvements
3. All dependent templates MUST be reviewed and updated
4. Migration plan required for breaking changes

### Compliance Verification
- All code reviews MUST verify compliance with these principles
- Task comments MUST reference task IDs from tasks.md
- Deviations MUST be justified in code comments or ADRs
- Complexity MUST be justified against the Simplicity First principle

### Version Control
- Commit after completing each task or logical unit
- Commit messages MUST reference task IDs (e.g., "T-003: Implement task display")
- Keep commits small and focused
- Never commit broken code to main branch

**Version**: 1.0.0 | **Ratified**: 2026-01-05 | **Last Amended**: 2026-01-05
