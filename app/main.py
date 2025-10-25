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
        command_args_list = command_with_args.split(" ", maxsplit=1)
        
        cmd = command_args_list[0]
        args = None
        if len(command_args_list) == 1:
            pass
        elif len(command_args_list) == 2:
            args = command_args_list[-1]
        else:
            print("Too many arguments")
        
        parsed_args = arg_parser(args)
        parsed_arg_str = " ".join(parsed_args)

        if cmd == BuiltinCommands.EXIT.value:
            exit_func(parsed_arg_str)
        elif cmd == BuiltinCommands.ECHO.value:
            echo_func(parsed_args)
            continue
        elif cmd == BuiltinCommands.TYPE.value:
            type_func(parsed_arg_str)
            continue
        elif cmd == BuiltinCommands.PWD.value:
            if parsed_args:
                print(f"{cmd}: command takes 0 args, {len(args)} provided")
            else:
                pwd_func()
            continue
        elif cmd == BuiltinCommands.CD.value:
            cd_func(parsed_arg_str)
            continue
        else:
            external_func(cmd, parsed_args)
            continue


if __name__ == "__main__":
    main()
