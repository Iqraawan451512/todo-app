# Delete Task Feature Specification

## Overview
This feature allows users to delete an existing task from the in-memory task management system with confirmation to prevent accidental deletion.

## Requirements

### Functional Requirements
- Users must be able to delete tasks via the console interface
- User must specify the task ID to delete
- System must validate that the task ID exists before attempting deletion
- System must prompt for confirmation before deleting
- System must remove the task from in-memory storage
- Deletion must be permanent (until application restart)

### Non-Functional Requirements
- Operation must be completed in-memory without file I/O
- Operation must complete within 100ms
- No external dependencies allowed
- Must handle invalid task IDs gracefully

## User Interface Flow
1. User selects "Delete a task" option from main menu (option 4)
2. System checks if any tasks exist; if not, displays "No tasks available to delete" and returns to menu
3. System prompts for task ID to delete
4. System validates that the ID is numeric
5. System checks if task exists; if not, displays error and returns to menu
6. System shows task title for confirmation
7. System prompts for confirmation: "Are you sure you want to delete task '{title}'? (y/N)"
8. If user confirms (y/yes), system deletes the task
9. If user doesn't confirm, system cancels deletion
10. System shows appropriate success or cancellation message
11. User returns to main menu

## Input Validation
- Task ID must be numeric
- Task ID must correspond to an existing task
- Confirmation must be 'y', 'yes' (case-insensitive) for deletion
- If validation fails, show appropriate error message and return to main menu

## Error Handling
- If task ID is not numeric, show message: "Invalid task ID. Please enter a number."
- If task ID doesn't exist, show message: "Task with ID {ID} not found."
- If deletion fails for any reason, show message: "Failed to delete task {ID}."
- No exceptions should be raised to the user
- System must continue running after errors

## Data Structure
- Access to in-memory task storage (dictionary mapping IDs to Task objects)
- Task objects must be removable from storage by ID
- Deletion must remove the key-value pair from the dictionary

## Success Criteria
- Specified task is removed from in-memory storage
- Task no longer appears in task listings
- User receives confirmation of successful deletion
- System continues to function normally after deletion