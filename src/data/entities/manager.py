from .member import Member
from .task import Task


class Manager(Member):
    def __init__(self, name: str, username: str):
        super().__init__(name, username)
        self.expertise: list[str] = []

    def addTask(self, task: Task) -> None:
        super().addTask(task)

        for tag in task.tags:
            if tag not in self.expertise:
                self.expertise.append(tag)
        print(self.name, " -> ", self.expertise)

    def getExpertise(self) -> list[str]:
        return self.expertise

    def __str__(self) -> str:
        member_str = super().__str__()
        expertise_str = (
            f"\nExpertise: {", ".join([expertise for expertise in self.expertise])}"
        )

        return member_str + expertise_str
