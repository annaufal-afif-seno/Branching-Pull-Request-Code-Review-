tasks = []

def add_task(title, assignee):
    task = {
        "title": title,
        "assignee": assignee,
        "status": "Pending"
    }
    tasks.append(task)
    return task

def show_tasks():
    return tasks