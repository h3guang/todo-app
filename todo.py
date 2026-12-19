#!/usr/bin/env python3
"""待办事项应用"""

todos = []

def add_todo(task):
    todos.append({"task": task, "done": False})
    print(f"已添加: {task}")

def list_todos():
    if not todos:
        print("没有待办事项")
        return
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo["done"] else "○"
        print(f"{i}. [{status}] {todo['task']}")

def delete_todo(index):
    if 0 <= index < len(todos):
        removed = todos.pop(index)
        print(f"已删除: {removed['task']}")
    else:
        print("无效的索引")

if __name__ == "__main__":
    add_todo("学习 Git")
    add_todo("写代码")
    list_todos()