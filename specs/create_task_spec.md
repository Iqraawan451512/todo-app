# Create Task Feature Specification

## Overview
This feature allows users to create new tasks in the in-memory task management system. Each task must have a unique numeric ID, a title, and a description.

## Requirements

### Functional Requirements
- Users must be able to create new tasks via the console interface
- Each task must have a unique numeric ID assigned automatically
- Each task must have a title field (string)
- Each task must have a description field (string)
- Each task must have a completion status (boolean, defaults to False)
- The system must validate that title and description are not empty
- The system must assign sequential IDs starting from 1

### Non-Functional Requirements
- Operation must be completed in-memory without file I/O
- Operation must complete within 100ms
- No external dependencies allowed
- Must handle invalid inputs gracefully

## User Interface Flow
1. User selects "Create a new task" option from main menu (option 2)
2. System prompts for task title
3. System prompts for task description
4. System validates input fields are not empty
5. System creates task with next available ID
6. System confirms task creation with ID number
7. User returns to main menu

## Input Validation
- Title must not be empty or contain only whitespace
- Description must not be empty or contain only whitespace
- If validation fails, show error message and return to main menu

## Error Handling
- If title or description is empty, show message: "Task title/description cannot be empty"
- No exceptions should be raised to the user
- System must continue running after validation errors

## Data Structure
- Task object with properties: id (int), title (str), description (str), completed (bool)
- In-memory storage as dictionary mapping IDs to Task objects
- ID counter to ensure uniqueness

## Success Criteria
- Task is created with unique ID
- Task is stored in memory
- User receives confirmation message with task ID
- Task appears in task listing