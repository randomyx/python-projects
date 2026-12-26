    #Libraries
from pathlib import Path
import argparse

    #pathlib file path
TASK_FILE = Path(__file__).parent / "tasklist.txt"

    #functions

COMPLETED_TAG = "@[C0MPLETED]@"

def load_tasks():
    if not TASK_FILE.exists():
        return []
    tasks = []
    with open(TASK_FILE, "r", encoding="utf-8") as file:
        for line in file:
            stripped = line.strip()
            if not stripped: continue
        
            parts = stripped.split(maxsplit=1)
            try:
                num=int(parts[0])
            except ValueError:
                continue
            
            text = parts[1].strip() if len(parts) > 1 else ""
            completed = COMPLETED_TAG in text
            clean_text = text.replace(COMPLETED_TAG, "").strip()
            if clean_text:
                tasks.append({"num":num, "text": clean_text, "completed": completed})
    return tasks

def save_tasks(tasks):
    with open(TASK_FILE, "w", encoding="utf-8") as file:
        for index, task in enumerate(tasks, start=1):
            suffix = f" {COMPLETED_TAG}" if task["completed"] else ""
            file.write(f"{index}   {task['text']}{suffix}\n")


#argparse syntax
def parse_args():

    class HelpFormatter(
        argparse.ArgumentDefaultsHelpFormatter,
        argparse.RawDescriptionHelpFormatter
    ):
        def __init__(self, prog):
            #max_help_position widens the left column so descriptions align neatly
            super().__init__(prog, max_help_position=35, width=90)

    parser = argparse.ArgumentParser(
        prog="command-line_manager",
        description=("TASK MANAGER\n\n"
        "A simple command-line task manager.\n\n"
        "Example Run:\n\n"
        "python3(or python based on your interpreter) command-line_manager.py --add 'Buy groceries'\n\n"
        "The line above just created a task!"
        ),
        formatter_class=HelpFormatter,
        epilog="Run 'python3(or python based on your interpreter) command-line_manager.py --more' to see additional configuration flags."
        )

    # Main commands
    main_group = parser.add_argument_group(
        title="Main Commands"
    )

    group = main_group.add_mutually_exclusive_group()

    group.add_argument("-a", "--add", metavar="TEXT", help="Add a task")
    group.add_argument("-l", "--list", help="Displays all tasks", action="store_true")
    group.add_argument("-c", "--complete", metavar="NUM", type=int, help="Marks a task as completed")

    # Additional commands
    extra_group = parser.add_argument_group(
        title="Additional Commands"
    )
    extra_group.add_argument(
        "-m", "--more",
        action="store_true",
        help="Display extended configuration options"
    )
    more_group = extra_group.add_mutually_exclusive_group()

    more_group.add_argument("-ca", "--clearall", help=argparse.SUPPRESS, action="store_true")
    more_group.add_argument("-cc", "--clearcomp", help=argparse.SUPPRESS, action="store_true") 
    more_group.add_argument("-d", "--delete", type=int, help=argparse.SUPPRESS)   


    args = parser.parse_args()
    if args.more and any((
        args.add is not None,
        args.list,
        args.complete is not None,
        args.delete is not None,
        args.clearcomp,
        args.clearall,
    )):
        parser.error("--more cannot be used with other commands")
    if all(value is None or value is False for value in vars(args).values()):
        parser.print_help()
        return None
    if args.more:
        print("""
            More Options:
            [-d] --delete       Delete a specific task
            [-cc] --clearcomp   Delete all completed tasks
            [-ca] --clearall    Delete all tasks
        """)
        parser.exit()
    return args


def main():
    args = parse_args()
    if not args:
        return
    if args.add is not None: 
        clean_input = args.add.strip()
        if not clean_input:
            print("\nTask text cannot be empty.")
            return
    
        tasks = load_tasks()
        tasks.append({"num": len(tasks) + 1, "text": clean_input, "completed": False})
        save_tasks(tasks)
        print(f"\nAdded task #{len(tasks)}: {clean_input}")

    elif args.list: #list function
        tasks = load_tasks()
        if not tasks:
            print("\nThere is no list to read. Try creating a list with '--add', or '--help' for more options.")
            return
        
        for index, task in enumerate(tasks, start=1):
            display_line = f"{index}   {task['text']}"
            if task["completed"]:
                print(f"\033[9m{display_line}\033[0m")
            else:
                print(display_line)

    elif args.complete is not None: #mark complete function
        if args.complete < 1:
            print("\nTask number must be 1 or greater.")
            return

        tasks = load_tasks()
        for task in tasks:
            if task["num"] == args.complete:
                if task["completed"]:
                    print(f"\nTask #{args.complete} is already complete.")
                    return
                task["completed"] = True
                save_tasks(tasks)
                print(f"\nMarked task #{args.complete} as complete!")
                return
        print(f"\nTask #{args.complete} was not found.")

    elif args.clearall:
        if not TASK_FILE.exists():
            print("\nThere is no list to clear. Try creating a list with '--add'!")  
            return
        
        check = input("Are you sure you would like to clear your whole list? This is irreversible. (y/n) ").strip().lower()
        if check in ("yes", "y"):
            with open(TASK_FILE, "w", encoding="utf-8") as file:
                pass
            print("\nList cleared.")
        else: print("\ncancelling...")



    elif args.delete is not None: # delete function
        if args.delete < 1:
            print("\nTask number must be 1 or greater.")
            return
        
        tasks = load_tasks()
        remaining = []
        for task in tasks:
            if task["num"] != args.delete:
                remaining.append(task)
        if len(remaining) == len(tasks):
            print(f"\nTask #{args.delete} was not found.")
            return

        save_tasks(remaining)
        print(f"\nDeleted task #{args.delete}!")

    elif args.clearcomp: #clear completed tasks function
        tasks = load_tasks()
        remaining = [task for task in tasks if not task['completed']]

        if len(remaining) == len(tasks):
            print("\nNo completed tasks found.")
            return
        
        save_tasks(remaining)
        print("\nCleared completed tasks!")
            


if __name__ == "__main__":
    main()