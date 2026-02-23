import json
import os

class Config:

    def __init__(self, env="dev"):
        self.env = env
        self.data = self._load()

    def _load(self):
        path = os.path.join(os.path.dirname(__file__), "config.json")
        with open(path) as f:
            config = json.load(f)
        return config[self.env]

    @property
    def base_url(self):
        return self.data["base_url"]

    @property
    def username(self):
        return self.data["username"]

    @property
    def password(self):
        return self.data["password"]

    @property
    def browser(self):
        return self.data["browser"]

    @property
    def timeout(self):
        return self.data["timeout"]