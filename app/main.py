import sys
import os
import subprocess

command_list = [
    "exit", "echo", "type"
]

def exit_func(arg: str):
    if arg == "0":
        os._exit(0)
    elif arg == "1":
        os._exit(1)


def echo_func(args: list):
    output = " ".join(args)
    print(output)

def type_func(arg: str):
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
            # os.execv(full_path, exec_args)
            subprocess.call(cwd=path, args=exec_args)
            return
    
    print(f"{cmd}: not found")
    return

def main():
    
    while True:
        sys.stdout.write("$ ")
        command_with_args = input()
        command_args_list = command_with_args.split(" ")
        
        cmd = command_args_list[0]
        args = command_args_list[1:]

        if cmd == "exit":
            arg_input = " ".join(args)
            exit_func(arg_input)
        elif cmd == "echo":
            echo_func(args)
            continue
        elif cmd == "type":
            arg_input = " ".join(args)
            type_func(arg_input)
            continue
        else:
            external_func(cmd, args)
            continue


if __name__ == "__main__":
    main()
