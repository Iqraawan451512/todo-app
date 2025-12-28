# Todo Console Application

This is a Phase 1 hackathon deliverable - an in-memory, console-based Python application for task management using Spec-Driven Development.

## Features

- Create tasks with unique IDs, titles, and descriptions
- View all tasks with completion status
- Update task titles and descriptions
- Delete tasks with confirmation
- Mark tasks as complete/incomplete
- Console-based menu interface

## Requirements

- Python 3.x
- No external dependencies
- In-memory storage only (no files/databases)
- All code generated via Claude Code following specifications

## Setup and Usage

1. Ensure you have Python 3.x installed
2. Run the application with: `python src/main.py`
3. Follow the on-screen menu prompts to manage your tasks

## Architecture

The application follows a clean architecture with separation of concerns:
- `src/task.py`: Defines the Task data model
- `src/task_manager.py`: Handles business logic for task operations
- `src/console_interface.py`: Manages user interface and input/output
- `src/main.py`: Main application entry point"# Hackatoon_2_toto_app" 
