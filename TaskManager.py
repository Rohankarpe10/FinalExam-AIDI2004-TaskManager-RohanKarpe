# Final Exam AIDI 2004 - Rohan Karpe

class TaskManager:
    def __init__(self):
        self.tasks = []

    def addTask(self, title, priority):
        """Adds a new task with a title and priority level."""
        task = {"id": len(self.tasks) + 1, "title": title, "priority": priority}
        self.tasks.append(task)
        return task
