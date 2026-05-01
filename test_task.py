from task import Task

def test_task_creation():
    task = Task("Buy groceries", "high")
    assert task.title == "Buy groceries"
    assert task.priority == "high"
    assert task.completed == False
    assert task.due_date == None

def test_task_default_priority():
    task = Task("Read book")
    assert task.priority == "medium"

def test_mark_complete():
    task = Task("Exercise")
    assert task.completed == False
    task.mark_complete()
    assert task.completed == True

def test_task_with_due_date():
    task = Task("Submit report", "high", "2026-05-10")
    assert task.due_date == "2026-05-10"

def test_task_str_incomplete():
    task = Task("Cook dinner", "low")
    result = str(task)
    assert "❌" in result
    assert "LOW" in result
    assert "Cook dinner" in result

def test_task_str_complete():
    task = Task("Cook dinner", "low")
    task.mark_complete()
    result = str(task)
    assert "✅" in result

