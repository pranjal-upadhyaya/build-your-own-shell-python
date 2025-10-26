import os
import re

arg = "'Hello' World. This is Pranjal"

args = arg.split()

def trim_arg(arg: str):
    if arg.startswith(" "):
        arg = arg.removeprefix(" ")
    if arg.endswith(" "):
        arg = arg.removesuffix(" ")
    return arg

print(trim_arg(" ") == "")