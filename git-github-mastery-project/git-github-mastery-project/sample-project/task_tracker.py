"""Tiny sample task tracker used for Git practice."""

tasks = ["Learn git status", "Create a commit", "Push to GitHub"]

def show_tasks():
    print("My Git Practice Tasks")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")

if __name__ == "__main__":
    show_tasks()
