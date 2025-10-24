import sys
from app.utilities.builtin_functions import echo_func, exit_func, external_func, type_func, pwd_func
from app.utilities.constants import BuiltinCommands


def main():
    
    while True:
        sys.stdout.write("$ ")
        command_with_args = input()
        command_args_list = command_with_args.split(" ")
        
        cmd = command_args_list[0]
        args = command_args_list[1:]

        if cmd == BuiltinCommands.EXIT.value:
            arg_input = " ".join(args)
            exit_func(arg_input)
        elif cmd == BuiltinCommands.ECHO.value:
            echo_func(args)
            continue
        elif cmd == BuiltinCommands.TYPE.value:
            arg_input = " ".join(args)
            type_func(arg_input)
            continue
        elif cmd == BuiltinCommands.PWD.value:
            if args:
                print(f"{cmd}: command takes 0 args, {len(args)} provided")
            else:
                pwd_func()
            continue
        else:
            external_func(cmd, args)
            continue


if __name__ == "__main__":
    main()
