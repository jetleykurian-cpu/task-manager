class Task:
    def __init__(self,title,priority="medium"):
        self.title = title 
        self.priority = priority
        self.completed = False

    def mark_complete(self):
        self.completed = True
    
    def __str__(self):
        status = "✅" if self.completed else "❌"
        return f"{status} [{self.priority.upper()}] {self.title}"
    