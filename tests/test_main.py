import pytest
from unittest.mock import MagicMock, patch

from pytaskr.task_manager import TaskManager, Task
from pytaskr.cli import main


class TestTask:
    def test_task_creation(self):
        """Test creating a task with a name and function."""
        task = Task("test_task", lambda: "result")
        assert task.name == "test_task"
        assert task.dependencies == []

    def test_task_run(self):
        """Test running a task returns the function result."""
        task = Task("test_task", lambda: 42)
        result = task.run()
        assert result == 42

    def test_task_with_dependencies(self):
        """Test creating a task with dependencies."""
        task = Task("test_task", lambda: None, dependencies=["dep1", "dep2"])
        assert task.dependencies == ["dep1", "dep2"]


class TestTaskManager:
    def test_add_task(self):
        """Test adding a task to the manager."""
        manager = TaskManager()
        task = Task("task1", lambda: None)
        manager.add_task(task)
        assert manager.get_task("task1") is task

    def test_add_duplicate_task(self):
        """Test adding a duplicate task raises ValueError."""
        manager = TaskManager()
        task = Task("task1", lambda: None)
        manager.add_task(task)
        with pytest.raises(ValueError):
            manager.add_task(task)

    def test_get_nonexistent_task(self):
        """Test getting a nonexistent task returns None."""
        manager = TaskManager()
        assert manager.get_task("nonexistent") is None

    def test_run_task(self):
        """Test running a single task by name."""
        manager = TaskManager()
        task = Task("task1", lambda: "done")
        manager.add_task(task)
        result = manager.run_task("task1")
        assert result == "done"

    def test_run_tasks_in_parallel(self):
        """Test running multiple tasks in parallel."""
        manager = TaskManager()
        results_collected = []
        manager.add_task(Task("task1", lambda: "result1"))
        manager.add_task(Task("task2", lambda: "result2"))
        results = manager.run_tasks_in_parallel()
        assert "task1" in results
        assert "task2" in results
        assert results["task1"] == "result1"
        assert results["task2"] == "result2"


class TestCLI:
    def test_help(self):
        """Test that --help works."""
        with pytest.raises(SystemExit) as exc_info:
            with patch("sys.argv", ["pytaskr", "--help"]):
                main()
        assert exc_info.value.code == 0

    def test_list_subcommand(self):
        """Test that 'list' subcommand works."""
        with patch("sys.argv", ["pytaskr", "list"]):
            # Should not raise (TaskManager has no tasks by default)
            main()
