from .types import OperationType, KeyValueType
from .exceptions import WriteConflictError
import os
import time

class WriteAheadLog:
    def __init__(self, log_dir):
        self.log_dir = log_dir
        self.entries = []

    def append(self, entry):
        file_name = os.path.join(self.log_dir, f'wal_{time.time()}.txt')
        with open(file_name, 'a') as wal_file:
            wal_file.write(str(entry) + '\n')
        self.entries.append(file_name)

    def load(self):
        entries = []
        for file in self.entries:
            with open(file, 'r') as wal_file:
                for line in wal_file:
                    entry = LogEntry(*line.strip().split(','))
                    entries.append(entry)
        return entries