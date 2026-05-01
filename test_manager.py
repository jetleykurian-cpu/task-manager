import os
from manager import TaskManager

def setup_manager():
    # delete tasks.json before each test so we start clean
    if os.path.exists("tasks.json"):
        os.remove("tasks.json")
    return TaskManager()

def test_add_task():
    manager = setup_manager()
    manager.add_task("Test Task 1", "high")
    assert len(manager._TaskManager__tasks) ==1
    assert manager._TaskManager__tasks[0].title == "Test Task 1"
    assert manager._TaskManager__tasks[0].priority == "high"    

def test_view_tasks_empty():
    manager = setup_manager()
    manager.view_tasks()
    assert len(manager._TaskManager__tasks) == 0
    

def test_complete_task():
    manager = setup_manager()
    manager.add_task("Test Task 2", "medium")
    manager.complete_task(1)
    assert manager._TaskManager__tasks[0].completed == True

def test_delete_tasks():
    manager = setup_manager()
    manager.add_task("Test task 3", "low")
    manager.add_task("Test task 4", "medium")
    manager.delete_task(1)
    assert len(manager._TaskManager__tasks) == 1
    assert manager._TaskManager__tasks[0].title == "Test task 4"

def test_invalid_complete():
    manager = setup_manager()
    manager.complete_task(99)
    assert len(manager._TaskManager__tasks) == 0
    

