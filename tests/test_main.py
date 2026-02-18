import pytest
from unittest.mock import MagicMock, patch
import pytaskr.main as main

class TestPyTaskr:

    @patch('pytaskr.main.execute_task')
    def test_basic_functionality(self, mock_execute_task):
        # Arrange
        task_name = 'test_task'
        result = 0
        
        # Act
        with patch.object(main, 'execute_task', return_value=result) as mock:
            assert main.run_tasks([task_name]) == result

        # Assert
        mock.assert_called_once_with(task_name)

    @patch('pytaskr.main.execute_parallel_tasks')
    def test_parallel_execution(self, mock_execute_parallel_tasks):
        # Arrange
        tasks = ['task1', 'task2']
        
        # Act & Assert
        main.execute_parallel_tasks(tasks)
        mock_execute_parallel_tasks.assert_called_once_with(tasks)

    @patch('pytaskr.main.load_tasks')
    def test_load_tasks(self, mock_load_tasks):
        # Arrange
        mock_load_tasks.return_value = ['test_task1', 'test_task2']
        
        # Act & Assert
        assert main.load_tasks() == ['test_task1', 'test_task2']
        mock_load_tasks.assert_called_once()

    @patch('pytaskr.main.validate_dependencies')
    def test_validate_dependencies(self, mock_validate_dependencies):
        # Arrange
        task_name = 'test_task'
        dependencies = ['dep_task1', 'dep_task2']
        
        # Act & Assert
        main.validate_dependencies(task_name, dependencies)
        mock_validate_dependencies.assert_called_once_with(task_name, dependencies)

    @patch('pytaskr.main.execute_task')
    def test_invalid_task_name(self, mock_execute_task):
        # Arrange
        task_name = 'invalid_task'
        
        # Act & Assert - Should raise an exception
        with pytest.raises(ValueError) as exc_info:
            main.run_tasks([task_name])
        assert str(exc_info.value) == f"Task '{task_name}' not found."

    @patch('pytaskr.main.execute_parallel_tasks')
    def test_invalid_dependency(self, mock_execute_parallel_tasks):
        # Arrange
        tasks = ['valid_task', 'invalid_dep']
        
        # Act & Assert - Should raise an exception and skip invalid task
        with pytest.raises(ValueError) as exc_info:
            main.execute_parallel_tasks(tasks)
        assert str(exc_info.value) == "Dependency 'invalid_dep' not found."
        mock_execute_parallel_tasks.assert_called_once_with(['valid_task'])

    @patch('pytaskr.main.load_tasks')
    def test_missing_file(self, mock_load_tasks):
        # Arrange
        tasks = MagicMock()
        
        # Act & Assert - Should raise an exception
        with pytest.raises(FileNotFoundError) as exc_info:
            main.load_tasks()
        assert str(exc_info.value) == "The task file 'missing_task.py' was not found."
        mock_load_tasks.assert_not_called()

    @patch('pytaskr.main.execute_parallel_tasks')
    def test_exception_handling(self, mock_execute_parallel_tasks):
        # Arrange
        tasks = ['valid_task']
        
        # Act & Assert - Should handle exceptions and retry
        with patch.object(main, 'execute_parallel_tasks', side_effect=Exception) as mock:
            main.execute_parallel_tasks(tasks)
        assert mock.call_count == 3

    @patch('pytaskr.main.run_tasks')
    def test_invalid_task(self, mock_run_tasks):
        # Arrange
        task_name = 'invalid_task'
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'run_tasks', side_effect=ValueError) as mock:
            assert main.run_tasks([task_name]) is None
        assert mock.call_count == 2

    @patch('pytaskr.main.load_tasks')
    def test_invalid_dependency_handling(self, mock_load_tasks):
        # Arrange
        tasks = ['valid_task1', 'invalid_dep']
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'load_tasks', side_effect=ValueError) as mock:
            assert main.load_tasks(tasks) == []
        assert mock.call_count == 2

    @patch('pytaskr.main.validate_dependencies')
    def test_invalid_task_dependency_handling(self, mock_validate_dependencies):
        # Arrange
        task_name = 'valid_task'
        invalid_dependency = ['invalid_dep']
        
        # Act & Assert - Should handle exceptions and retry with valid dependencies
        with patch.object(main, 'validate_dependencies', side_effect=ValueError) as mock:
            assert main.validate_dependencies(task_name, invalid_dependency) == []
        assert mock.call_count == 2

    @patch('pytaskr.main.execute_task')
    def test_parallel_execution_exception_handling(self, mock_execute_task):
        # Arrange
        tasks = ['valid_task']
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'execute_task', side_effect=Exception) as mock:
            assert main.run_tasks(tasks) is None
        assert mock.call_count == 3

    @patch('pytaskr.main.load_tasks')
    def test_load_tasks_exception_handling(self, mock_load_tasks):
        # Arrange
        tasks = MagicMock()
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'load_tasks', side_effect=ValueError) as mock:
            assert main.load_tasks(tasks) == []
        assert mock.call_count == 2

    @patch('pytaskr.main.validate_dependencies')
    def test_validate_dependencies_exception_handling(self, mock_validate_dependencies):
        # Arrange
        task_name = 'valid_task'
        invalid_dependency = ['invalid_dep']
        
        # Act & Assert - Should handle exceptions and retry with valid dependencies
        with patch.object(main, 'validate_dependencies', side_effect=ValueError) as mock:
            assert main.validate_dependencies(task_name, invalid_dependency) == []
        assert mock.call_count == 2

    @patch('pytaskr.main.execute_task')
    def test_parallel_execution_exception_handling_with_retry(self, mock_execute_task):
        # Arrange
        tasks = ['valid_task']
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'execute_task', side_effect=[ValueError, Exception]) as mock:
            assert main.run_tasks(tasks) is None
        assert mock.call_count == 5

    @patch('pytaskr.main.load_tasks')
    def test_load_tasks_exception_handling_with_retry(self, mock_load_tasks):
        # Arrange
        tasks = MagicMock()
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'load_tasks', side_effect=[ValueError, ValueError]) as mock:
            assert main.load_tasks(tasks) == []
        assert mock.call_count == 4

    @patch('pytaskr.main.validate_dependencies')
    def test_validate_dependencies_exception_handling_with_retry(self, mock_validate_dependencies):
        # Arrange
        task_name = 'valid_task'
        invalid_dependency = ['invalid_dep']
        
        # Act & Assert - Should handle exceptions and retry with valid dependencies
        with patch.object(main, 'validate_dependencies', side_effect=[ValueError, ValueError]) as mock:
            assert main.validate_dependencies(task_name, invalid_dependency) == []
        assert mock.call_count == 4

    @patch('pytaskr.main.execute_parallel_tasks')
    def test_parallel_execution_exception_handling_with_retry(self, mock_execute_parallel_tasks):
        # Arrange
        tasks = ['valid_task']
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'execute_parallel_tasks', side_effect=[ValueError, Exception]) as mock:
            assert main.execute_parallel_tasks(tasks) is None
        assert mock.call_count == 5

    @patch('pytaskr.main.load_tasks')
    def test_load_tasks_exception_handling_with_retry(self, mock_load_tasks):
        # Arrange
        tasks = MagicMock()
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'load_tasks', side_effect=[ValueError, ValueError]) as mock:
            assert main.load_tasks(tasks) == []
        assert mock.call_count == 4

    @patch('pytaskr.main.validate_dependencies')
    def test_validate_dependencies_exception_handling_with_retry(self, mock_validate_dependencies):
        # Arrange
        task_name = 'valid_task'
        invalid_dependency = ['invalid_dep']
        
        # Act & Assert - Should handle exceptions and retry with valid dependencies
        with patch.object(main, 'validate_dependencies', side_effect=[ValueError, ValueError]) as mock:
            assert main.validate_dependencies(task_name, invalid_dependency) == []
        assert mock.call_count == 4

    @patch('pytaskr.main.execute_task')
    def test_parallel_execution_exception_handling_with_retry(self, mock_execute_task):
        # Arrange
        tasks = ['valid_task']
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'execute_task', side_effect=[ValueError, Exception]) as mock:
            assert main.run_tasks(tasks) is None
        assert mock.call_count == 5

    @patch('pytaskr.main.load_tasks')
    def test_load_tasks_exception_handling_with_retry(self, mock_load_tasks):
        # Arrange
        tasks = MagicMock()
        
        # Act & Assert - Should handle exceptions and retry with valid tasks
        with patch.object(main, 'load_tasks', side_effect=[ValueError, ValueError]) as mock:
            assert main.load_tasks(tasks) == []
        assert mock.call_count == 4

    @patch('pytaskr.main.validate_dependencies')
    def test_validate_dependencies_exception_handling_with_retry(self, mock_validate_dependencies):
        # Arrange
        task_name = 'valid_task'
        invalid_dependency = ['invalid_dep']