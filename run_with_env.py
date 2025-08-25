import os
import sys
import subprocess
from env_loader import JsonEnvLoader

def read_command_from_file(file_path: str):
    with open(file_path, "r") as f:
        content = f.read().strip()
    if not content:
        raise ValueError(f"Command file '{file_path}' is empty")
    return content.split()

def main():
    if len(sys.argv) < 3:
        print("Usage: python run_with_env.py <config.json> <command.txt>")
        sys.exit(1)

    config_file = sys.argv[1]
    command_file = sys.argv[1]

    loader = JsonEnvLoader(config_file)
    loader.load()

    command = read_command_from_file(command_file)
    print(f"Running command from {command_file}: {' '.join(command)}\n")

    result = subprocess.run(command, env=os.environ)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()
