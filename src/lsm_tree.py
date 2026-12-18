from .types import KeyValueType, OperationType, LevelType
from .log import Log
from .wal import WriteAheadLog
from .bloom_filter import BloomFilter
import os
import shutil

class LSMTree:
    def __init__(self, data_dir, log_dir, bloom_filter_size=10000, bloom_filter_hash_count=10):
        self.data_dir = data_dir
        self.log_dir = log_dir
        self.bloom_filter = BloomFilter(bloom_filter_size, bloom_filter_hash_count)
        self.log = Log(log_dir)
        self.levels = {LevelType.BASE: [], LevelType.MERGED: []}

    def _flush_level(self, level):
        # Implement logic to flush level to storage
        pass

    def _merge(self, source_level, target_level):
        # Implement logic to merge levels
        pass

    def put(self, key, value):
        key_type = KeyValueType.STRING if isinstance(key, str) else KeyValueType.INTEGER
        op_entry = LogEntry(key, value, OperationType.PUT, LevelType.BASE)
        self.log.append(op_entry)
        self.bloom_filter.add(key)
        # Further processing based on key type and value

    def get(self, key):
        key_type = KeyValueType.STRING if isinstance(key, str) else KeyValueType.INTEGER
        if not self.bloom_filter.contains(key):
            return None
        # Search through levels to find value
        return None

    def delete(self, key):
        key_type = KeyValueType.STRING if isinstance(key, str) else KeyValueType.INTEGER
        op_entry = LogEntry(key, None, OperationType.DELETE, LevelType.BASE)
        self.log.append(op_entry)
        self.bloom_filter.add(key)
