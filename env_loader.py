import os
import json

class JsonEnvLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.env_vars = {}

    def load(self):
        try:
            with open(self.file_path, "r") as f:
                self.env_vars = json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"JSON file not found: {self.file_path}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format in {self.file_path}: {e}")

        for key, value in self.env_vars.items():
            os.environ[key] = str(value)
            print(f"Set {key}={value}")

    def get(self, key: str, default=None):
        return os.environ.get(key, default)

    def all(self):
        return {key: os.environ.get(key) for key in self.env_vars.keys()}
