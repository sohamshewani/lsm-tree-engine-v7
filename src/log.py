from .types import OperationType, KeyValueType, LevelType
from .exceptions import WriteConflictError
import os
import time

class LogEntry:
    def __init__(self, key, value, operation, level, timestamp=None):
        self.key = key
        self.value = value
        self.operation = operation
        self.level = level
        self.timestamp = timestamp if timestamp else time.time()

    def __repr__(self):
        return f'LogEntry(key={self.key}, value={self.value}, operation={self.operation}, level={self.level}, timestamp={self.timestamp})'

class Log:
    def __init__(self, log_dir):
        self.log_dir = log_dir
        self.log_files = []

    def append(self, entry):
        file_name = os.path.join(self.log_dir, f'log_{entry.timestamp}.txt')
        with open(file_name, 'a') as log_file:
            log_file.write(str(entry) + '\n')
        self.log_files.append(file_name)

    def load(self):
        entries = []
        for file in self.log_files:
            with open(file, 'r') as log_file:
                for line in log_file:
                    entry = LogEntry(*line.strip().split(','))
                    entries.append(entry)
        return entries
