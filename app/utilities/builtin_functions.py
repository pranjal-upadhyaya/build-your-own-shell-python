import os
import re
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
    reconstructed_arg = " ".join(args)
    output = echo_arg_parser(reconstructed_arg)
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
    parsed_path = path_parser(arg)
    try:
        os.chdir(parsed_path)
    except:
        print(f"cd: {parsed_path}: No such file or directory")
    return

def path_parser(arg: str):

    wd = ""

    path_elements = arg.split(os.sep)

    for element in path_elements:
        if element == "~":
            wd = os.environ['HOME']
        elif element == ".":
            if not wd:
                wd = os.getcwd()
            else:
                wd = wd
        elif element == "..":
            if not wd:
                wd = os.getcwd()
            temp_path_elements = wd.split(os.sep)
            wd = os.sep.join(temp_path_elements[:-1])
        else:
            wd = os.sep.join([wd, element])

    wd = wd.replace("//", "/")

    return wd

def echo_arg_parser(input: str):
    
    output_str_list = []

    arg_list = list(input)

    quote_enabled = False

    prev_arg = ""

    for arg in arg_list:
        if arg == " " and prev_arg == " " and quote_enabled is False:
            prev_arg = arg
            continue
        elif arg == " " and prev_arg == " " and quote_enabled is True:
            output_str_list.append(arg)
            prev_arg = arg
            continue
        elif arg == "'" and quote_enabled is True:
            quote_enabled = False
            prev_arg = arg
            continue
        elif arg == "'" and quote_enabled is False:
            quote_enabled = True
            prev_arg = arg
            continue
        else:
            output_str_list.append(arg)
            prev_arg = arg
            continue

    output_str = "".join(output_str_list)

    return output_str
    # for arg in args:
    #     quote_split = arg.split('')
    #     if len(quote_split) == 1 and quote_enabled is False:
    #         if arg != "":
    #             output_str_list.append(quote_split[0])
    #         else:
    #             continue
    #     elif len(quote_split) == 1 and quote_enabled is True:
    #         output_str_list.append(quote_split[0])
    #     elif len(quote_split) != 1:
    #         for quoted_str in quote_split:
    #             if quoted_str == "" and quote_enabled is False:
    #                 quote_enabled = True
    #             if quoted_str == "" and quote_enabled is True:

                