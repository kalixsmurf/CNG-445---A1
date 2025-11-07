from .member import Member
from .task import Task
from .manager import Manager


class Team:
    def __init__(self, code: str, name: str):
        self.code: str = code
        self.name: str = name
        self.members: list[Member] = []
        self.manager: Manager | None = None

    def addMember(self, newMember: Member) -> None:
        self.members.append(newMember)

    def isManagerExperiencedWith(self, expertise: str):
        pass

    def getManager(self) -> Manager | None:
        return self.manager

    def setManager(self, member: Manager):
        self.manager = member

    def getUrgentTasks(self) -> list[Task]:
        return [task for member in self.members for task in member.getUrgentTasks()]

    def getWorkload(self) -> int:
        return sum([member.getWorkload() for member in self.members])

    def getBusiestMember(self) -> Member:
        return max(self.members, key=lambda member: member.getWorkload())

    def getTasksByProperty(self, name: str, val: str) -> list[Task]:
        return [
            task
            for member in self.members
            for task in member.getTasksByProperty(name, val)
        ]
