from typing import Dict


class Repository:

    def __init__(self):
        self.data: Dict = {}

    def add(self, key, value):
        self.data[key] = value

    def get(self, key):
        return self.data.get(key)

    def exists(self, key):
        return key in self.data

    def all(self):
        return self.data

    def clear(self):
        self.data.clear()