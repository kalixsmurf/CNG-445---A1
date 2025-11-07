from .menuCallbacks import MenuCallbacks as mc
from typing import Any
from .parser import parseFile, Team


def initMenu():
    team_list: list[Team] | None = parseFile()
    while True:
        menuLoop(team_list)


def menuLoop(team_list: list[Team] | None):
    _callbackList: Any = [
        mc.PrintManagersByExpertise,
        mc.PrintUrgentTasks,
        mc.PrintTeamWorkloads,
        mc.PrintBusiestMembers,
        mc.PrintTasksByProperty,
        mc.Exit,
    ]
    _menuPrompt = """
    Task Management Analyser

\t 1- Print Managers by Expertise
\t 2- Print Urgent Tasks
\t 3- Print Team Workloads
\t 4- Print Busiest Members
\t 5- Print Tasks by Property
\t 6- Exit
\t > """

    choice: int = int(input(_menuPrompt))

    (
        _callbackList[choice - 1](team_list)
        if choice > 0 and choice < 7
        else print("Invalid choice")
    )
