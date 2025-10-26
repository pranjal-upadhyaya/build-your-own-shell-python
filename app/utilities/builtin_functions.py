from contextlib import redirect_stderr, redirect_stdout
import os
import sys
import subprocess
from .constants import BuiltinCommands


def exit_func(arg: str):
    if arg == "0":
        os._exit(0)
    elif arg == "1":
        os._exit(1)
    else:
        print(f"exit: invalid arg {arg} for command")

def echo_func(args: list, stdout_filename: str | None = None, stderr_filename: str | None = None, stdout_mode: str = "w", stderr_mode: str = "w"):
    original_stdout = sys.stdout
    original_stderr = sys.stderr
    reconstructed_arg = " ".join(args)

    stdout_redirected = False
    stderr_redirected = False
    
    stdout = sys.stdout
    stderr = sys.stderr
    if stdout_filename:
        stdout = open(stdout_filename, stdout_mode)
        stdout_redirected = True
        sys.stdout = stdout
    if stderr_filename:
        stderr = open(stderr_filename, stderr_mode)
        stderr_redirected = True
        sys.stderr = stderr
    
    print(reconstructed_arg)
    
    if stdout_redirected:
        sys.stdout = original_stdout
    if stderr_redirected:
        sys.stderr = original_stderr

    return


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

def external_func(cmd: str, args: list = [], stdout_filename: str | None = None, stderr_filename: str | None = None, stdout_mode: str = "w", stderr_mode: str = "w"):
    sys_path = os.environ['PATH']

    paths = sys_path.split(os.pathsep)

    for path in paths:
        full_path = os.path.join(path, cmd)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            exec_args = [cmd]
            exec_args.extend(args)
            stdout = None
            stderr = None
            if stdout_filename:
                stdout = open(stdout_filename, stdout_mode)
            if stderr_filename:
                stderr = open(stderr_filename, stderr_mode)
            subprocess.call(exec_args, stdout=stdout, stderr=stderr)
            
            if stdout:
                stdout.close()
            if stderr:
                stderr.close()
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

def arg_parser(input: str | None):

    if not input:
        return []

    parser_arg_list = []

    char_list = list(input)

    quote_enabled = False

    quote_char_list = ("'", '"')
    escape_char = "\\"
    escape_triggered = False
    quote_char = ""

    cur_arg = ""

    for char in char_list:
        if char == " " and quote_enabled is False:
            if not escape_triggered:
                if cur_arg:
                    parser_arg_list.append(cur_arg)
                cur_arg = ""
            else:
                cur_arg += char
                escape_triggered = False
            continue
        elif char == " " and quote_enabled is True:
            cur_arg += char
            continue
        elif char in quote_char_list and quote_enabled is True:
            if char == quote_char:
                if not escape_triggered:
                    quote_enabled = False
                else:
                    cur_arg += char
                    escape_triggered = False
            else:
                if escape_triggered:
                    cur_arg += "\\"
                    escape_triggered = False
                cur_arg += char
            continue
        elif char in quote_char_list and quote_enabled is False:
            if not escape_triggered:
                quote_char = char
                quote_enabled = True
                continue
            else:
                cur_arg += char
                escape_triggered = False
        elif char == escape_char and quote_enabled is True:
            if quote_char == "'":
                cur_arg += char
            else:
                if escape_triggered is False:
                    escape_triggered = True
                else:
                    cur_arg += char
                    escape_triggered = False
        elif char == escape_char and quote_enabled is False:
            if escape_triggered == False:
                escape_triggered = True
            else:
                cur_arg += char
                escape_triggered = False
            continue
        else:
            if escape_triggered and not quote_enabled:
                escape_triggered = False
            elif escape_triggered and quote_enabled:
                cur_arg += "\\"
                escape_triggered = False
            cur_arg += char
            continue
    
    if cur_arg:
        parser_arg_list.append(cur_arg)

    return parser_arg_list

def trim_arg(arg: str):
    if arg.startswith(" "):
        arg = arg.removeprefix(" ")
    if arg.endswith(" "):
        arg = arg.removesuffix(" ")
    return arg
                