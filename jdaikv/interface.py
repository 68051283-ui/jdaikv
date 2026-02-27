def parse_command() -> None:
    cmd = input("🐱~: ")
    cmd = cmd.upper()
    
    # TODO(P4): Implement this
    if cmd == "EXIT":
        exit()
    else:
        print("Invalid command")
