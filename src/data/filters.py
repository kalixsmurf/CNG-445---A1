class Filters:
    managerFilter = r"^(?P<first_name>\w+)\s+(?P<last_name>[\w\s]+)\s+<(?P<username>!\w+)>$"
    
    memberFilter = r"^(?P<first_name>\w+)\s+(?P<last_name>[\w\s]+)\s+<(?P<username>[^!]\w*)>$"

    teamFilter = r"^(?P<team_name>\w+)\s+<(?P<team_code>\w+)>\s+->\s+(?P<members>.*)$"

    taskFilter = r"^\[(?P<task_id>\w+)\]\s+(?P<description>.*?)\s+@(?P<assignee>\w+)\s*(?P<properties>.*)$"