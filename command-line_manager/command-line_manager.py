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
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-a", "--add", help="add an item to your task list")
    group.add_argument("-l", "--list", help="shows every task that hasn't been deleted", action="store_true")
    group.add_argument("-c", "--complete", type=int, help="marks a task done, but doesn't remove it")
    group.add_argument("-d", "--delete", type=int, help="removes one selected task")   
    group.add_argument("-cc", "--clearcomp", help="removes every completed task", action="store_true") 
    group.add_argument("-ca", "--clearall", help="clears the whole list", action="store_true")
    args = parser.parse_args()
    if not any(vars(args).values()):
        parser.print_help()
        return None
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
        remaining = [task for task in tasks if task["num"] != args.delete]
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