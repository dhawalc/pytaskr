# task_manager.py

from typing import List, Dict, Callable, Any, Union
import threading
import concurrent.futures

class Task:
    def __init__(self, name: str, func: Callable, dependencies: List[str] = None):
        self.name = name
        self.func = func
        self.dependencies = dependencies if dependencies else []
        self.result = None
        self.lock = threading.Lock()

    def run(self) -> Any:
        with self.lock:
            return self.func()

class TaskManager:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.executor = concurrent.futures.ThreadPoolExecutor()

    def add_task(self, task: Task):
        if task.name in self.tasks:
            raise ValueError(f"Task with name '{task.name}' already exists.")
        self.tasks[task.name] = task

    def get_task(self, name: str) -> Task:
        return self.tasks.get(name)

    def run_tasks_in_parallel(self) -> Dict[str, Any]:
        results = {}
        futures = {}

        # Collect tasks that have no dependencies
        ready_tasks = [name for name, task in self.tasks.items() if not task.dependencies]

        while ready_tasks:
            for name in ready_tasks:
                task = self.get_task(name)
                future = self.executor.submit(task.run)
                futures[name] = future

            # Wait for the first completed task
            done, not_done = concurrent.futures.wait(futures.values(), return_when=concurrent.futures.FIRST_COMPLETED)

            for future in done:
                name = [k for k, v in futures.items() if v == future][0]
                try:
                    results[name] = future.result()
                except Exception as e:
                    results[name] = f"Error: {e}"
                del futures[name]

                # Mark dependent tasks as ready
                dependent_tasks = [t for t, task in self.tasks.items() if name in task.dependencies and t not in results]
                ready_tasks.extend(dependent_tasks)

            # Clear completed futures
            for future in done:
                del futures[future]

        return results

    def run_task(self, name: str) -> Any:
        try:
            task = self.get_task(name)
            return task.run()
        except Exception as e:
            return f"Error: {e}"

# Example usage:
# task_manager = TaskManager()
# task_manager.add_task(Task("task1", lambda: print("Running task1")))
# task_manager.add_task(Task("task2", lambda: print("Running task2"), dependencies=["task1"]))
# results = task_manager.run_tasks_in_parallel()
# print(results)