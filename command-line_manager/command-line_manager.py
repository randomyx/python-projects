    #Libraries
from pathlib import Path
import argparse

    #pathlib file path
TASK_FILE = Path(__file__).parent / "tasklist.txt"


    #argparse syntax
parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group()
group.add_argument("-a", "--add", help="add an item to your task list")
group.add_argument("-l", "--list", help="shows every task that hasn't been deleted", action="store_true")
group.add_argument("-c", "--complete", help="marks a task done, but doesn't remove it")
#group.add_argument("-d", "--delete", help="removes one selected task")     [in progress]
#group.add_argument("-cc", "--clearcomp", help="removes every completed task")  [in progress]
group.add_argument("-ca", "--clearall", help="clears the whole list", action="store_true")

args = parser.parse_args()



if args.add:    #add function
    while True:
        try:
            with open("tasklist.txt", "r", encoding="utf-8") as file:
                lines = len(file.readlines())
            break
        except FileNotFoundError:
            with open("tasklist.txt", "w", encoding="utf-8") as file:
                pass
    with open("tasklist.txt", "a", encoding="utf-8") as file:
        file.write(f"{lines + 1}   {args.add}\n")

elif args.list: #list function
    try:
        with open("tasklist.txt", "r", encoding="utf-8") as file:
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
    with open("tasklist.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    updated_lines= []
    for line in lines:
        if line and line[0] == str(args.complete):
            stripped = line.rstrip("\r\n")
            updated_lines.append(f"{stripped} @[C0MPLETED]@ \n")
        else:
            updated_lines.append(line)

        with open("tasklist.txt", "w", encoding="utf-8") as file:
            file.writelines(updated_lines)

elif args.clearall:
    check = input("Are you sure you would like to clear your whole list? This is irreversable. (y/n) ")
    if check in ("yes", "y"):
        with open("tasklist.txt", "w", encoding="utf-8") as file:
            pass
        print("\nList cleared.")
    else: print("\ncancelling...")


"""
elif args.delete: #delete function
    with open("tasklist.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

        found = False
        for line in lines:
            if line[0] and line == args.delete:
                line.replace(line[0],"")
                found = True
        
        if found == True:
            for line in lines: 
                if line[0].isdigit() and line.isdigit():
                    line.replace(line[0], "")
                else:
                    pass
            with open("tasklist.txt", "r", encoding="utf-8") as file:
                newlines = file.readlines()
            with open("tasklist.txt", "w", encoding="utf-8") as file:
                for line in newlines:
                    pass #!!!Continue later, rewrite the lines with the new line number in front of the task.
"""



"""
elif args.clearcomp: #clear completed tasks function
    pass
"""



