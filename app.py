tasks = []
def add_task(title):
    t = {"id": len(tasks)+1, "title": title, "done": False}
    tasks.append(t); return t
def list_tasks():
    return tasks
if __name__ == "__main__":
    add_task("Apprendre Claude Code")
    add_task("Construire taskizer")
    for t in list_tasks():
        print(f"[{'x' if t['done'] else ' '}] {t['id']}. {t['title']}")
