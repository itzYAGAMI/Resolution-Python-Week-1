import argparse
import sys
import os
import json

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return json.load(file)

def save_task(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=2)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("task", type=str, nargs="?", help="Task to add, follow with --due and date for adding a due date")
    parser.add_argument("-l", "--list", help = "List all tasks", action = "store_true")
    #parser.add_argument("-c", "--complete", type=int, help="Mark a task as complete by ID")
    parser.add_argument("-s", "--setstatus", nargs=2, metavar=('ID', 'STATUS'), help="Set a task status (e.g., --setstatus 1 complete)")
    parser.add_argument("-d", "--delete", type=int, help="Delete a task by ID")
    parser.add_argument("-v", "--version", help = "Gives the version of this project", action = "version", version = "Todo List 1.0")
    parser.add_argument("--due", type=str, help="Input due date for the task (e.g., DD-MM-YYYY or tomorrow, etc.) then Task ID", default=None)
    parser.add_argument("-c", "--clear", help = "Clears all the tasks", action = "store_true")
    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    if args.clear:
        save_task([])
        print("All Tasks cleared")
        sys.exit(0)

    elif args.list:
        tasks = load_tasks()
        if len(tasks) == 0:
            print("No tasks found") 
            sys.exit(0)
            
        for task in tasks:
            status = "x" if task["done"] else " "
            due_str = f"[Due: {task.get('due')}]" if task.get('due') else "[No Due Date]"
            print(f"[{status}] {task['id']}: {task['task']} {due_str}")
        sys.exit(0)

    elif args.setstatus:
        tasks = load_tasks()
        status = args.setstatus[1]
        try:
            id = int(args.setstatus[0])
        except:
            print("Error: ID must be an integer")
        if status not in ["complete", "incomplete"]:
            print("Status must be \"complete\" or \"incomplete\"")
            sys.exit(1)
        for task in tasks:
            if task["id"] == id:
                task["done"] = True if status == "complete" else False
                save_task(tasks)
                print(f"Task {id} marked as {status}")
                break
        else:
            print(f"Task {id} not found")

    elif args.delete:
        tasks=load_tasks()
        for i in range(0,len(tasks)):
            task = tasks[i]
            if task["id"] == args.delete:
                tasks.pop(i)
                save_task(tasks)
                print(f"Task with ID of {args.delete} deleted")
                break
        else: 
            print("No such task found")

    elif args.task:
        tasks = load_tasks()
        if len(tasks) == 0:
            new_id = 1
        else:
            new_id = tasks[-1]["id"] + 1
            
        tasks.append({"id": new_id, "task": args.task, "done": False, "due": args.due})
        save_task(tasks)

        print(f"Task '{args.task}' added with ID of {new_id}")

    else:
        print("Error: Invalid input or no task provided")
        parser.print_help(sys.stderr)
        sys.exit(1)
    '''elif args.complete:
        tasks = load_tasks()
        for task in tasks:
            if task["id"] == args.complete:
                task["done"] = True
                save_task(tasks)
                print(f"Task {args.complete} marked as complete")
                break'''

if __name__ == "__main__":
    main()