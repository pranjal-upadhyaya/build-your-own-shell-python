import sys
import readline

from .utilities.key_bind_utility import get_matching_cmd
from .utilities.builtin_functions import (
    echo_func, 
    exit_func, 
    external_func, 
    type_func, 
    pwd_func,
    cd_func,
    arg_parser
)
from .utilities.constants import BuiltinCommands


readline.set_completer(get_matching_cmd)
readline.set_completer_delims(' ')
readline.parse_and_bind('tab: complete')
# readline.parse_and_bind('"\C-i": complete')

def main():
    
    while True:
        sys.stdout.write("$ ")
        command_with_args = input()
        command_args_list = arg_parser(command_with_args)
        
        cmd = command_args_list.pop(0)
        
        args = command_args_list
        # print(f"args: {args}")

        stdout = None
        stdout_index = None
        stdout_mode = "w"

        stderr = None
        stderr_index = None
        stderr_mode = "w"
        
        for index in range(len(args)):
            if args[index] == ">" or args[index] == "1>":
                stdout_index = index
            elif args[index] == "2>":
                stderr_index = index
            elif args[index] == ">>" or args[index] == "1>>":
                stdout_index = index
                stdout_mode = "a"
            elif args[index] == "2>>":
                stderr_index = index
                stderr_mode = "a"
            else:
                continue

        if stderr_index is not None and stdout_index is not None:
            print(f"Support for redirecting stdout and stderr are not supported within the same command")
        elif stdout_index is not None and stderr_index is None:
            stdout = args[stdout_index+1]
            args = args[:stdout_index]
        elif stderr_index is not None and stdout_index is None:
            stderr = args[stderr_index+1]
            args = args[:stderr_index]
        else:
            pass

        
        parsed_arg_str = " ".join(args)

        if cmd == BuiltinCommands.EXIT.value:
            exit_func(parsed_arg_str)
        elif cmd == BuiltinCommands.ECHO.value:
            echo_func(args, stdout, stderr, stdout_mode, stderr_mode)
            continue
        elif cmd == BuiltinCommands.TYPE.value:
            type_func(parsed_arg_str)
            continue
        elif cmd == BuiltinCommands.PWD.value:
            if args:
                print(f"{cmd}: command takes 0 args, {len(args)} provided")
            else:
                pwd_func()
            continue
        elif cmd == BuiltinCommands.CD.value:
            cd_func(parsed_arg_str)
            continue
        else:
            external_func(cmd, args, stdout, stderr, stdout_mode, stderr_mode)
            continue


if __name__ == "__main__":
    main()
