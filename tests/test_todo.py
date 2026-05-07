from src.todo import add_task, show_tasks

def test_add_task():
    add_task("Belajar GitHub", "Pongo")
    tasks = show_tasks()

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Belajar GitHub"
    assert tasks[0]["assignee"] == "Pongo"
    assert tasks[0]["status"] == "Pending"