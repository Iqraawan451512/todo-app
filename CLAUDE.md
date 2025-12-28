# Claude Code Instructions

This document provides instructions for generating and modifying features using Claude Code for the Todo Console Application.

## Project Structure

The project follows a modular structure:
- `src/task.py`: Task data model
- `src/task_manager.py`: Business logic for task operations
- `src/console_interface.py`: User interface and input/output handling
- `src/main.py`: Main application entry point

## Generating New Features

When adding new features using Claude Code:

1. Follow the existing architectural patterns
2. Maintain separation of concerns between data model, business logic, and UI
3. Ensure all user inputs are validated
4. Implement proper error handling without exposing stack traces
5. Keep all data in-memory (no file I/O)
6. Maintain the console-based interface

## Common Modifications

### Adding a new menu option:
1. Update the `display_menu()` method in console_interface.py
2. Add a new case in the main loop in `run()` method
3. Create a new method to handle the functionality
4. Update the `get_user_choice()` validation if needed

### Adding validation rules:
1. Add validation logic in the appropriate interface method
2. Provide clear error messages to users
3. Return to the main menu after validation errors

### Extending the Task model:
1. Add new properties to the Task class in task.py
2. Update the constructor to initialize new properties
3. Update string representation if needed
4. Update the creation methods to handle new properties