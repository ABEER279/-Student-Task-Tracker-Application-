import json
import os
import random
from datetime import datetime

class Task:
    """Represents a single task with an ID, title, description, and creation timestamp."""
    def __init__(self, task_id, title, description, created_at):
        self.id = task_id
        self.title = title
        self.description = description
        self.created_at = created_at

    def __str__(self):
        """Human-readable representation of the task."""
        return (f"id: {self.id}\ntitle: {self.title}\ndescription: {self.description}\n"
                f"created: {self.created_at}\n{'-'*30}")

    def to_dict(self):
        """Converts the Task object to a dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at
        }

class TaskManager:
    """Manages all application operations: CRUD, file handling, and error handling."""
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = []
        self.load_from_file()

    def load_from_file(self):
        """Loads tasks from the JSON file into memory."""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for task_data in data:
                    task = Task(
                        task_data['id'],
                        task_data['title'],
                        task_data['description'],
                        task_data['created_at']
                    )
                    self.tasks.append(task)
            print(f"Loaded {len(self.tasks)} tasks from {self.filename}.")
        except FileNotFoundError:
            print(f"Starting with no existing tasks. File '{self.filename}' not found.")
        except json.JSONDecodeError:
            print(f"Error reading JSON from '{self.filename}'. Starting with no tasks.")

    def save_to_file(self):
        """Saves current tasks from memory to the JSON file."""
        data = [task.to_dict() for task in self.tasks]
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"Tasks successfully saved to {self.filename}.")
        except IOError as e:
            print(f"Error saving file: {e}")

    def add_task(self, title, description):
        """Creates a new Task object and adds it to the list."""
        new_id = random.randint(100, 999) 
        created_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        new_task = Task(new_id, title, description, created_time)
        self.tasks.append(new_task)
        print("Task added successfully!")

    def view_tasks(self):
        """Displays all tasks currently managed."""
        if not self.tasks:
            print("No tasks found.")
            return
        print("\n===== Current Tasks =====")
        for task in self.tasks:
            print(task)

    def update_task(self, task_id_to_update, new_title, new_description):
        """Finds a task by ID and updates its details."""
        found = False
        for task in self.tasks:
            if task.id == task_id_to_update:
                task.title = new_title
                task.description = new_description
                print(f"Task ID {task_id_to_update} updated successfully!")
                found = True
                break
        if not found:
            print(f"Error: Task ID {task_id_to_update} not found.")

    def delete_task(self, task_id_to_delete):
        """Finds a task by ID and removes it from the list."""
        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id_to_delete]
        
        if len(self.tasks) < initial_count:
            print(f"Task ID {task_id_to_delete} deleted successfully!")
        else:
            print(f"Error: Task ID {task_id_to_delete} not found.")

def main():
    manager = TaskManager()

    while True:
        print("\n===== Student Task Tracker =====")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Task Title: ")
            description = input("Description: ")
            if title and description:
                manager.add_task(title, description)
            else:
                print("Title and description cannot be empty.")
        
        elif choice == '2':
            manager.view_tasks()
        
        elif choice == '3':
            manager.view_tasks()
            try:
                task_id = int(input("Enter the ID of the task to update: "))
                new_title = input("Enter new title: ")
                new_description = input("Enter new description: ")
                manager.update_task(task_id, new_title, new_description)
            except ValueError:
                print("Invalid input. Please enter a numerical ID.")

        elif choice == '4':
            manager.view_tasks()
            try:
                task_id = int(input("Enter the ID of the task to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("Invalid input. Please enter a numerical ID.")

        elif choice == '5':
            print("Saving tasks and exiting...")
            manager.save_to_file()
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
