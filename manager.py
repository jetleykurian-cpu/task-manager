from task import Task
import json
import os

class TaskManager:
    def __init__(self):
        self.__tasks = []
        self.__load()
    
    def __save(self):
        data = [
            {
                "title": t.title,
                "priority": t.priority,
                "completed": t.completed,
                "due_date": t.due_date

            }
            for t in self.__tasks
        ]
        with open("tasks.json","w") as f:
            json.dump(data,f,indent=2)
    
    def __load(self):
        if not os.path.exists("tasks.json"):
            return
        with open("tasks.json", "r") as f:
            data = json.load(f)
        for item in data:
            task = Task(item["title"], item["priority"], item.get("due_date"))
            task.completed = item["completed"]
            self.__tasks.append(task)

    
    def add_task(self,title,priority="medium", due_date=None):
        task = Task(title,priority, due_date)
        self.__tasks.append(task)
        print(f"Task added: {title}")
        self.__save()
    
    def view_tasks(self):
        if not self.__tasks:
            print("No task yet.")
            return
        for i,task in enumerate(self.__tasks):
            print(f"{i+1}. {task}")

    def complete_task(self,index):
        try:
            self.__tasks[index - 1].mark_complete()
            print(f"Task{index} marked complete.")
            self.__save()
        except IndexError:
            print("Invalid task index.")
            
    
    def delete_task(self,index):
        try:
            removed = self.__tasks.pop(index - 1)
            print(f"Deleted: {removed.title}")
            self.__save()
        except IndexError:
            print("Invalid task index.")
            