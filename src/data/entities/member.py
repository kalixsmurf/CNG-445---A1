from .task import Task


class Member:
    def __init__(self, name: str, username: str):
        self.name = name
        self.username = username
        self.tasks: list[Task] = []

    def addTask(self, task: Task):
        self.tasks.append(task)

    def getTasksByProperty(self, name: str, value: str) -> list[Task]:
        return [task for task in self.tasks if task.hasProperty(name, value)]

    def getUrgentTasks(self) -> list[Task]:
        return [task for task in self.tasks if task.isUrgent()]

    def getWorkload(self) -> int:
        return sum([task.getEstimatedHours() for task in self.tasks])

    def __str__(self) -> str:
        output = f"Team Member: {self.name} ({self.username})\n"
        output += "--- Assigned Tasks ---\n"
        if not self.tasks:
            output += "No tasks assigned.\n"
        else:
            for i, task in enumerate(self.tasks):
                task_details = str(task).replace("\n", "\n\t")
                output += f"  {i+1}. Task:\n    {task_details}\n"

        return output
