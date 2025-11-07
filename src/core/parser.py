from data import Filters
import re
import os
from data.entities.team import Team, Member, Task
from data.entities.manager import Manager
from typing import Any


def _loadFile(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as file:
        content = file.readlines()
    return content


def parseFile(target: str = "data.txt") -> list[Team] | None:

    search_paths = [
        os.path.join(os.getcwd(), target),  # ./data.txt
        os.path.join("\\".join(os.getcwd().split("\\")[:-1]), target),  # ../data.txt
    ]
    content: list[str] | None = None
    loaded_path: str = ""

    for path in search_paths:
        try:
            content = _loadFile(path)
            loaded_path = path
            break
        except FileNotFoundError:
            continue

    if content is None:
        print(f"Error: '{target}' file couldn't found in following locations:")
        for p in search_paths:
            print(f"- {p}")
        return None

    print(f"File loaded successfully: {loaded_path}\n")

    task_list: list[dict[str, str | Any]] = []
    member_list: list[dict[str, str | Any]] = []
    manager_list: list[dict[str, str | Any]] = []
    team_list: list[dict[str, str | Any]] = []

    for line in content:
        line = line.replace("\n", "").strip()
        member = re.search(Filters.memberFilter, line)
        manager = re.search(Filters.managerFilter, line)
        team = re.search(Filters.teamFilter, line)
        task = re.search(Filters.taskFilter, line)

        if member:
            member_list.append(member.groupdict())
        elif task:
            task_list.append(task.groupdict())
        elif manager:
            manager_list.append(manager.groupdict())
        elif team:
            team_list.append(team.groupdict())
        else:
            continue
    return loadData(team_list, member_list, manager_list, task_list)


def loadData(
    teamlist: list[dict[str, Any]],
    memberList: list[dict[str, Any]],
    managerList: list[dict[str, Any]],
    taskList: list[dict[str, Any]],
) -> list[Team]:
    all_people: dict[str, Member] = {}

    for m_data in managerList:
        full_name = f'{m_data["first_name"]} {m_data["last_name"]}'

        clean_username = m_data["username"].lstrip("!")

        manager: Manager = Manager(full_name, clean_username)
        all_people[clean_username] = manager

    for m_data in memberList:
        username = m_data["username"]

        if username not in all_people:
            full_name = f'{m_data["first_name"]} {m_data["last_name"]}'
            member = Member(full_name, username)
            all_people[username] = member

    # Task creation and assignment
    all_tasks: list[Task] = []

    for t_data in taskList:
        task = Task(t_data["task_id"], t_data["description"])

        props_string = t_data["properties"]
        if props_string:
            parts = props_string.strip().split("#")

            for part in parts:
                part = part.strip()
                if not part:
                    continue

                if ":" in part:
                    try:
                        name, value = part.split(":", 1)
                        task.addProperty(name.strip(), value.strip())
                    except ValueError:
                        print(
                            f"Uyarı: Hatalı formatlı özellik '{part}' yok sayıldı (Task: {task.code})."
                        )
                else:
                    task.addTag(part.lower())

        # Task assignment
        assignee_username = t_data["assignee"].lstrip("@").strip()
        if assignee_username in all_people:
            assignee = all_people[assignee_username]
            assignee.addTask(task)
        else:
            continue

        all_tasks.append(task)

    final_teams: list[Team] = []

    for t_data in teamlist:
        team = Team(t_data["team_code"], t_data["team_name"])

        member_usernames_str = t_data["members"]
        member_usernames_list = [
            name.strip() for name in member_usernames_str.split(",")
        ]

        for username in member_usernames_list:
            if not username:
                continue

            if username in all_people:
                person = all_people[username]

                if isinstance(person, Manager):
                    team.setManager(person)
                team.addMember(person)
            else:
                continue

        final_teams.append(team)

    """print(
        f"Veri yüklemesi tamamlandı. {len(final_teams)} takım, {len(all_people)} kişi ve {len(all_tasks)} görev yüklendi."
    )""" # DEBUG: Deserialization process
    return final_teams
