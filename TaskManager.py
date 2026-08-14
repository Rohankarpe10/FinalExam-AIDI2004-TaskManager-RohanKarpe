# Final Exam AIDI 2004 - Rohan Karpe

class TaskManager:
    def __init__(self):
        self.tasks = []

    def addTask(self, title, priority):
        """Adds a new task with a title and priority level."""
        task = {"id": len(self.tasks) + 1, "title": title, "priority": priority}
        self.tasks.append(task)
        return task

    def deleteTask(self, task_id):
        """Deletes a task from the task list by its unique ID."""
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
        return self.tasks
