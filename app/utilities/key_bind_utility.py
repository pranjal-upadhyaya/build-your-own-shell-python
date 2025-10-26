from .constants import BuiltinCommands
from .search_utility import  CommandTree


def get_cmd_tree():
    command_tree = CommandTree()
    for cmd in BuiltinCommands:
        command_tree.insert_conmand(cmd=cmd.value)

    return command_tree


def get_matching_cmd(text: str, state: int):
    command_tree = get_cmd_tree()

    matching_cmds = command_tree.search_by_prefix(text)
    # print(state)

    if not matching_cmds:
        print("\x07")
        return None

    if state < len(matching_cmds):
        return matching_cmds[state] + " "
    else:
        return None
        # state = state % len(matching_cmds)
        # return matching_cmds[state]
