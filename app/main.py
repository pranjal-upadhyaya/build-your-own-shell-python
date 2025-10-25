import sys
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


def main():
    
    while True:
        sys.stdout.write("$ ")
        command_with_args = input()
        command_args_list = arg_parser(command_with_args)
        
        cmd = command_args_list.pop(0)
        
        args = command_args_list
        
        parsed_arg_str = " ".join(args)

        if cmd == BuiltinCommands.EXIT.value:
            exit_func(parsed_arg_str)
        elif cmd == BuiltinCommands.ECHO.value:
            echo_func(args)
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
            external_func(cmd, args)
            continue


if __name__ == "__main__":
    main()
