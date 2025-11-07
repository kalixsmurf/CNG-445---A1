from sys import exit
from data.entities.team import Team
from data.entities.manager import Manager
import matplotlib.pyplot as plt


class MenuCallbacks:
    @staticmethod
    def PrintManagersByExpertise(teamList: list[Team]) -> None:
        target_expertise = (
            input("Enter expertise tag to filter by (e.g., testing, backend): ")
            .strip()
            .lower()
        )
        print(f"\n--- Managers with Expertise: {target_expertise} ---")

        found = False

        for team in teamList:
            manager: Manager | None = team.getManager()
            if manager is None:
                continue
            expertise_list = [e.lower() for e in manager.getExpertise()]

            if target_expertise in expertise_list:
                print(str(manager))
                found = True

        if not found:
            print(f"No managers found with expertise: {target_expertise}")

    @staticmethod
    def PrintUrgentTasks(teamList: list[Team]) -> None:
        print("\n--- Urgent Tasks Per Team ---")
        overall_found = False

        for team in teamList:
            urgent_tasks = team.getUrgentTasks()

            print(f"\n[TEAM: {team.name}]")

            if not urgent_tasks:
                print("  No urgent tasks assigned to this team.")
            else:
                for task in urgent_tasks:
                    print("  --------------------")
                    print(str(task))
                overall_found = True

        if not overall_found:
            print("\nNo urgent tasks found in the system.")

    @staticmethod
    def PrintTeamWorkloads(teamList: list[Team]) -> None:
        labels: list[str] = []
        sizes: list[int] = []

        for team in teamList:
            try:
                workload = team.getWorkload()
                if workload > 0:
                    labels.append(team.name)
                    sizes.append(workload)
            except AttributeError:
                print(
                    f"Error: getTeamWorkload method not found in Team class for {team.name}."
                )
                return

        if not sizes:
            print("\nNo teams found with assigned tasks (Workload = 0).")
            return

        plt.pie(sizes, labels=labels)  # type: ignore
        plt.title("Team Workloads")  # type: ignore
        plt.show()  # type: ignore

    @staticmethod
    def PrintBusiestMembers(teamList: list[Team]) -> None:
        print("\n--- Busiest Member Per Team ---")

        for team in teamList:
            print(f"\n[TEAM: {team.name}]")
            try:
                members_with_workload = [(m, m.getWorkload()) for m in team.members]
            except AttributeError:
                print("Error: getWorkload method not implemented in Member class.")
                return

            active_members = [item for item in members_with_workload if item[1] > 0]

            if not active_members:
                print("  No tasks assigned to this team members.")
                continue

            sorted_members = sorted(active_members, key=lambda x: x[1], reverse=True)

            busiest_member, max_workload = sorted_members[0]

            print(f"  Busiest Member (Workload: {max_workload}h):")
            print(str(busiest_member))

    @staticmethod
    def PrintTasksByProperty(teamList: list[Team]) -> None:
        prop_name = input("Enter property name (e.g., status): ").strip()
        prop_value = input(f"Enter value for '{prop_name}' (e.g., completed): ").strip()

        print(f"\n--- Tasks with {prop_name} = {prop_value} Per Team ---")
        overall_found = False

        for team in teamList:
            print(f"\n[TEAM: {team.name}]")
            team_found = False

            for member in team.members:
                filtered_tasks = member.getTasksByProperty(prop_name, prop_value)

                if filtered_tasks:
                    if not team_found:
                        print(f"  Tasks found in team {team.name}:")
                        team_found = True
                        overall_found = True

                    for task in filtered_tasks:
                        print(f"    - Member: {member.username}")
                        print(str(task))

            if not team_found:
                print(
                    f"  No tasks matching {prop_name} = {prop_value} found for team {team.name}."
                )

        if not overall_found:
            print("\nNo matching tasks found across all teams.")

    @staticmethod
    def Exit():
        print("Quitting ...")
        exit()
