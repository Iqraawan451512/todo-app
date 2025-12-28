# Update Task Feature Specification

## Overview
This feature allows users to update the title and/or description of an existing task in the in-memory task management system.

## Requirements

### Functional Requirements
- Users must be able to update task title and description via the console interface
- User must specify the task ID to update
- User can update title, description, or both
- System must validate that the task ID exists before attempting update
- System must allow partial updates (update only title or only description)
- If user doesn't want to change a field, they can leave it unchanged by pressing Enter

### Non-Functional Requirements
- Operation must be completed in-memory without file I/O
- Operation must complete within 100ms
- No external dependencies allowed
- Must handle invalid task IDs gracefully

## User Interface Flow
1. User selects "Update a task" option from main menu (option 3)
2. System checks if any tasks exist; if not, displays "No tasks available to update" and returns to menu
3. System prompts for task ID to update
4. System validates that the ID is numeric
5. System checks if task exists; if not, displays error and returns to menu
6. System shows current task details
7. System prompts for new title (with current value shown, press Enter to keep current)
8. System prompts for new description (with current value shown, press Enter to keep current)
9. System updates specified fields only
10. System confirms update with success/failure message
11. User returns to main menu

## Input Validation
- Task ID must be numeric
- Task ID must correspond to an existing task
- If validation fails, show appropriate error message and return to main menu

## Error Handling
- If task ID is not numeric, show message: "Invalid task ID. Please enter a number."
- If task ID doesn't exist, show message: "Task with ID {ID} not found."
- If update fails for any reason, show message: "Failed to update task {ID}."
- No exceptions should be raised to the user
- System must continue running after errors

## Data Structure
- Access to in-memory task storage (dictionary mapping IDs to Task objects)
- Task objects must have updateable title and description properties
- Update operation must modify existing Task object in place

## Success Criteria
- Specified task fields are updated correctly
- Other task properties remain unchanged
- User receives confirmation of successful update
- Updated task appears correctly when viewed