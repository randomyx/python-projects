# Command-Line Task Manager

A simple Python command-line task manager for managing everyday tasks. 


## Features:
  This contains a few main features such as:
  + adding a task
  + deleting a task
  + checking your task list
  + finishing a task
  + clearing all completed tasks
  + clearing all tasks(regardless of completion status)


## Storage:
  The program automatically generates a file called tasklist.txt to store your tasks. This allows your task list to persis between uses of the program.
  
## How to Run
  First of all, make sure python is installed. Then, open a terminal in the project directory and run: 
  ~~~python
  python3 command-line_manager.py
  ~~~
  Depending on your Python version, you may need to use 'python' instead of 'python3'.
  Running the program without arguments displays the help menu.
  ### Examples
  Add a task:
  ~~~python
  python3 command-line_manager.py --add "Do Geometry homework."
  ~~~
  View your tasks: 
  ~~~python
  python3 command-line_manager.py --list"
  ~~~
  Delete a task:
  ~~~python
  python3 command-line_manager.py --delete 1
  ~~~
  '1' just means the index of the task.
  
  Complete a task:
  ~~~python
  python3 command-line_manager.py -complete 1
  ~~~
  View additional commands:
  ~~~python
  python3 command-line_manager.py --more
  ~~~
  

## Tips
  + Make sure when you are adding a task with multiple words you enclose the string in quotation marks.
  + Some commands require additional arguments, such as a task description or task number.
  + Task numbers correspond to the indexes displayed when viewing your task list. 
  
