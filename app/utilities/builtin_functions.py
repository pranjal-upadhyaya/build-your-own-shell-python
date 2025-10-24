import os
import subprocess
from .constants import BuiltinCommands


def exit_func(arg: str):
    if arg == "0":
        os._exit(0)
    elif arg == "1":
        os._exit(1)
    else:
        print(f"exit: invalid arg {arg} for command")

def echo_func(args: list):
    output = " ".join(args)
    print(output)

def type_func(arg: str):
    command_list = [command.value for command in BuiltinCommands]
    if arg in command_list:
        print(f"{arg} is a shell builtin")
        return

    sys_path = os.environ['PATH']

    paths = sys_path.split(os.pathsep)

    for path in paths:
        full_path = os.path.join(path, arg)
        if os.path.isfile(full_path) and os.access(path = full_path, mode = os.X_OK):
            print(f"{arg} is {full_path}")
            return
    
    print(f"{arg}: not found")
    return

def external_func(cmd: str, args: list = []):
    sys_path = os.environ['PATH']

    paths = sys_path.split(os.pathsep)

    for path in paths:
        full_path = os.path.join(path, cmd)
        if os.path.isfile(full_path) and os.access(path = full_path, mode = os.X_OK):
            exec_args = [cmd]
            exec_args.extend(args)
            subprocess.call(cwd=path, args=exec_args)
            return
    
    print(f"{cmd}: not found")
    return

def pwd_func():
    cwd = os.getcwd()
    print(cwd)
    return

def cd_func(arg: str):
    if not arg:
        return
    try:
        os.chdir(arg)
    except:
        print(f"cd: {arg}: No such file or directory")
    return