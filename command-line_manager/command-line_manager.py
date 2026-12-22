    #Libraries
from pathlib import Path
import argparse

    #pathlib file path
TASK_FILE = Path(__file__).parent / "tasklist.txt"

    #renumbering tasks function
def save_renumbered_tasks(lines, skip_delete_num=None, remove_completed=False):
    kept_texts = []
    other_lines = []
    found = False

    for line in lines:
        stripped = line.lstrip()
        if not stripped:
            continue

        parts = stripped.split(maxsplit=1)
        try:
            task_num = int(parts[0])
        except ValueError:
            other_lines.append(line)
            continue

        task_text = parts[1].strip() if len(parts) > 1 else ""

        if skip_delete_num is not None and task_num == skip_delete_num:
            found = True
            continue

        if remove_completed and "@[C0MPLETED]@" in task_text:
            found = True
            continue

        kept_texts.append(task_text)

    if (skip_delete_num is not None or remove_completed) and not found:
        return False

    with open(TASK_FILE, "w", encoding="utf-8") as file:
        for new_num, task_text in enumerate(kept_texts, start=1):
            file.write(f"{new_num}   {task_text}\n")
        for extra_line in other_lines:
            file.write(extra_line)

    return True


    #argparse syntax
parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group()
group.add_argument("-a", "--add", help="add an item to your task list")
group.add_argument("-l", "--list", help="shows every task that hasn't been deleted", action="store_true")
group.add_argument("-c", "--complete", type=int, help="marks a task done, but doesn't remove it")
group.add_argument("-d", "--delete", type=int, help="removes one selected task")   
group.add_argument("-cc", "--clearcomp", help="removes every completed task", action="store_true") 
group.add_argument("-ca", "--clearall", help="clears the whole list", action="store_true")

args = parser.parse_args()



if args.add:    #add function
    while True:
        try:
            with open(TASK_FILE, "r", encoding="utf-8") as file:
                lines = len(file.readlines())
            break
        except FileNotFoundError:
            with open(TASK_FILE, "w", encoding="utf-8") as file:
                pass
    with open(TASK_FILE, "a", encoding="utf-8") as file:
        file.write(f"{lines + 1}   {args.add}\n")

elif args.list: #list function
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            empty = True
            for line in file:
                if "@[C0MPLETED]@" in line:
                    line = line.replace("@[C0MPLETED]@", "")
                    print(f"\033[9m{line.strip()}\033[0m")
                else:
                    print(line.strip())
                empty = False
            if empty:
                print("\nThere is no list to read. Try creating a list with '-add', or '--help' for more options.") 
    except FileNotFoundError:
        print("\nThere is no list to read. Try creating a list with '-add', or '--help' for more options.")

elif args.complete: #mark complete function
    with open(TASK_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    updated_lines = []
    for line in lines:
        if line and line[0] == str(args.complete):
            stripped = line.rstrip("\r\n")
            updated_lines.append(f"{stripped} @[C0MPLETED]@ \n")
        else:
            updated_lines.append(line)

        with open(TASK_FILE, "w", encoding="utf-8") as file:
            file.writelines(updated_lines)

elif args.clearall:
    check = input("Are you sure you would like to clear your whole list? This is irreversable. (y/n) ")
    if check in ("yes", "y"):
        with open(TASK_FILE, "w", encoding="utf-8") as file:
            pass
        print("\nList cleared.")
    else: print("\ncancelling...")



elif args.delete is not None: # delete function
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("\nThere isn't a list to delete from. Create a new list with '--add'! ")
        lines = []

    if lines:
        if save_renumbered_tasks(lines, skip_delete_num=args.delete):
            print(f"Deleted task #{args.delete}!")
        else:
            print(f"\nTask #{args.delete} was not found.")


elif args.clearcomp: #clear completed tasks function
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("\nThere isn't a list to clear from. Create a new list with '--add'! ")
        lines = []


    if lines:
        if save_renumbered_tasks(lines, remove_completed=True):
            print("Cleared completed tasks!")
        else:
            print("\nNo completed tasks found.")
        




