from typing import Dict

class CommandNode:

    def __init__(self):
        self.children: Dict[str, CommandNode] = {}
        self.is_command_end: bool = False


class CommandTree:

    def __init__(self):
        self.root = CommandNode()

    def insert_conmand(self, cmd: str):
        current_node = self.root
        for char in cmd:
            if current_node.children.get(char) is None:
                current_node.children[char] = CommandNode()
            current_node = current_node.children[char]
        current_node.is_command_end = True

    def search_by_prefix(self, cmd: str):

        matching_cmds = []

        current_node = self.root

        match = ""
        for char in cmd:
            if current_node.children.get(char) is None:
                return []
            else:
                current_node = current_node.children[char]
                match += char

        matching_cmds = self.collect_matches(matching_cmds, match, current_node)

        return matching_cmds

    def collect_matches(self, matching_cmds: list, match: str, current_node: CommandNode):
        
        if current_node.is_command_end == True:
            matching_cmds.append(match)

        if current_node.children:
            for child_char in current_node.children:
                child_node = current_node.children[child_char]
                extended_match = match + child_char
                matching_cmds = self.collect_matches(matching_cmds, extended_match, child_node)

        return matching_cmds