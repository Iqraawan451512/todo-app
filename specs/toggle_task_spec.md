# Mark Task Complete/Incomplete Feature Specification

## Overview
This feature allows users to toggle the completion status of an existing task in the in-memory task management system.

## Requirements

### Functional Requirements
- Users must be able to toggle task completion status via the console interface
- User must specify the task ID to update
- System must validate that the task ID exists before attempting update
- System must toggle the completion status from complete to incomplete or vice versa
- Completion status must be boolean (True for complete, False for incomplete)

### Non-Functional Requirements
- Operation must be completed in-memory without file I/O
- Operation must complete within 100ms
- No external dependencies allowed
- Must handle invalid task IDs gracefully

## User Interface Flow
1. User selects "Mark task as complete/incomplete" option from main menu (option 5)
2. System checks if any tasks exist; if not, displays "No tasks available" and returns to menu
3. System prompts for task ID to toggle
4. System validates that the ID is numeric
5. System checks if task exists; if not, displays error and returns to menu
6. System toggles the completion status of the task
7. System shows confirmation message with new status: "Task {ID} marked as {completed/incomplete}"
8. User returns to main menu

## Input Validation
- Task ID must be numeric
- Task ID must correspond to an existing task
- If validation fails, show appropriate error message and return to main menu

## Error Handling
- If task ID is not numeric, show message: "Invalid task ID. Please enter a number."
- If task ID doesn't exist, show message: "Task with ID {ID} not found."
- If toggle fails for any reason, show message: "Failed to update task {ID}."
- No exceptions should be raised to the user
- System must continue running after errors

## Data Structure
- Access to in-memory task storage (dictionary mapping IDs to Task objects)
- Task objects must have a boolean 'completed' property that can be toggled
- Toggle operation must flip the boolean value in place

## Success Criteria
- Task completion status is toggled correctly
- Other task properties remain unchanged
- User receives confirmation of new status
- Updated status appears correctly when tasks are viewed