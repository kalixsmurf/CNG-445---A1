class Task:
    def __init__(self, code: str, name: str):
        self.code = code
        self.name = name
        self.tags: list[str] = []
        self.properties: dict[str, str] = {}

    def addTag(self, newTag: str) -> None:
        self.tags.append(newTag)

    def addProperty(self, name: str, value: str) -> None:
        self.properties[name] = value

    def getEstimatedHours(self) -> int:
        try:
            return int(self.properties["estimatedhours"])
        except (KeyError, ValueError):
            return 0

    def isUrgent(self) -> bool:
        return "urgent" in self.tags

    def hasProperty(self, name: str, val: str) -> bool:
        if name in self.properties:
            return self.properties[name] == val
        else:
            return False

    def __str__(self) -> str:
        output = f"[{self.code}] {self.name}"
        tags_str = " ".join([f"#{tag}" for tag in self.tags])
        if tags_str:
            output += f" {tags_str}"

        props_str = " ".join(
            [f"#{name}:{value}" for name, value in self.properties.items()]
        )
        if props_str:
            output += f" {props_str}"

        return output
