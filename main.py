import argparse
from typing import List, Dict
from concurrent.futures import ThreadPoolExecutor
from task_manager import TaskManager

def main(tasks: List[Dict], max_workers: int = 5) -> None:
    """
    Entry point for the pytaskr script.
    
    Args:
        tasks (List[Dict]): A list of dictionaries representing tasks to run. Each dictionary should contain 'name', 'script', and 'dependencies' keys.
        max_workers (int): Maximum number of workers to use for parallel execution.
        
    Returns:
        None
    """
    task_manager = TaskManager()
    
    try:
        # Register tasks with the manager
        for task in tasks:
            task_manager.register_task(task['name'], task['script'], task['dependencies'])
        
        # Execute tasks in parallel
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {executor.submit(task_manager.execute_task, name): name for name in task_manager.task_names()}
            
            for future in futures:
                try:
                    result = future.result()
                    print(f"Task '{result['name']}' completed successfully.")
                except Exception as e:
                    print(f"Error executing task '{futures[future]}': {e}")
    
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A simple, lightweight task runner for Python scripts.")
    parser.add_argument('--tasks', type=str, nargs='+', required=True,
                        help='List of tasks to run. Each task should be a JSON string.')
    parser.add_argument('--max-workers', type=int, default=5,
                        help='Maximum number of workers for parallel execution (default: 5).')
    
    args = parser.parse_args()
    
    tasks = [eval(task) for task in args.tasks]
    main(tasks, max_workers=args.max_workers)