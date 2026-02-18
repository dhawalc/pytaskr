import sys
from typing import List, Optional
import argparse
from pytaskr.task_manager import TaskManager

def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description='pytaskr - A simple, lightweight task runner for Python scripts.')
    
    subparsers = parser.add_subparsers(dest='command')
    
    # Task list
    subparsers.add_parser('list', help='List all available tasks.')

    # Task run
    run_parser = subparsers.add_parser('run', help='Run a specific task.')
    run_parser.add_argument('task_name', type=str, help='Name of the task to run.')
    
    return parser.parse_args()

def main() -> None:
    """Main function to handle command line arguments and execute tasks."""
    args = parse_args()
    
    if args.command == 'list':
        list_tasks()
    elif args.command == 'run':
        run_task(args.task_name)
    else:
        sys.exit('Invalid command.')

def list_tasks() -> None:
    """List all available tasks."""
    task_manager = TaskManager()
    tasks = task_manager.get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("Available Tasks:")
    for task in tasks:
        print(f" - {task}")

def run_task(task_name: str) -> None:
    """Run a specific task."""
    try:
        task_manager = TaskManager()
        task_manager.run_task(task_name)
        print(f"Task '{task_name}' executed successfully.")
    except Exception as e:
        sys.exit(f"Failed to execute task '{task_name}': {e}")

if __name__ == "__main__":
    main()