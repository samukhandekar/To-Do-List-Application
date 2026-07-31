# To-Do List Application

A simple command-line to-do list application that helps you manage your tasks efficiently.

## Features

- **Add Tasks**: Add one or multiple tasks at once (comma-separated)
- **View Tasks**: Display all your tasks with their completion status
- **Mark Tasks as Done**: Mark tasks as completed
- **Delete Tasks**: Remove tasks from your list
- **Edit Tasks**: Update task descriptions
- **Interactive Menu**: User-friendly command-line interface

## Requirements

- Python 3.x

## Installation

1. Clone or download this project to your local machine
2. Navigate to the project directory:
   ```bash
   cd To-Do-List-Application
   ```

## How to Use

1. **Run the Application**:
   ```bash
   python task.py
   ```

2. **Main Menu Options**:
   - **Option 1 - Add Task(s)**: Enter one or more tasks separated by commas
     ```
     Example: Buy groceries, Finish report, Call mom
     ```
   
   - **Option 2 - View Tasks**: Display all your tasks with their current status (Done/Not Done)
   
   - **Option 3 - Mark Task as Done**: Select a task by its number to mark it as completed
   
   - **Option 4 - Delete Task**: Remove a task by selecting its number
   
   - **Option 5 - Edit Task**: Modify an existing task by selecting its number and entering the new task description
   
   - **Option 6 - Exit**: Close the application

## Example Workflow

```
====== TO-DO LIST MENU ======
1. Add Task(s)
2. View Tasks
3. Mark Task as Done
4. Delete Task
5. Edit Task
6. Exit

Enter your choice: 1
Enter tasks (comma separated): Buy milk, Clean house, Study Python
✅ 3 task(s) added successfully!

Enter your choice: 2
========== YOUR TASKS ==========
1. Buy milk [❌ Not Done]
2. Clean house [❌ Not Done]
3. Study Python [❌ Not Done]

Total Tasks: 3
================================

Enter your choice: 3
(View Tasks displayed)
Enter task number to mark as done: 1
🎉 Task marked as done!

Enter your choice: 6
👋 Exiting... Bye!
```

## Notes

- Tasks are stored in memory during the session
- Data is not persisted after exiting the application
- Task numbers are displayed starting from 1
- Invalid inputs are handled gracefully with error messages

## Future Enhancements

- Persistent storage (save tasks to a file)
- Task priority levels
- Due dates
- Data export functionality
- GUI interface

## License

This project is open source and available for personal use.
