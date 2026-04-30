class Task:
    def __init__(self,title,priority="medium", due_date=None):
        self.title = title 
        self.priority = priority
        self.completed = False
        self.due_date = due_date

    def mark_complete(self):
        self.completed = True
    
    def __str__(self):
        status = "✅" if self.completed else "❌"
        due = f" (Due: {self.due_date})" if self.due_date else ""
        return f"{status} [{self.priority.upper()}] {self.title}{due}"
    