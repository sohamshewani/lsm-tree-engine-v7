import unittest
from .lsm_tree import LSMTree, KeyValueType, OperationType, LevelType
from .types import LogEntry
from .log import Log
from .wal import WriteAheadLog
from .bloom_filter import BloomFilter
import os

class TestLSMTree(unittest.TestCase):
    def setUp(self):
        self.tree = LSMTree('test_data', 'test_logs', bloom_filter_size=100, bloom_filter_hash_count=2)
        self.log = Log('test_logs')
        self.wal = WriteAheadLog('test_logs')
        self.bloom_filter = BloomFilter(100, 2)

    def test_put(self):
        self.tree.put('key', 'value')
        log_entries = self.log.load()
        self.assertEqual(len(log_entries), 1)
        self.assertEqual(log_entries[0].key, 'key')
        self.assertEqual(log_entries[0].value, 'value')
        self.assertEqual(log_entries[0].operation, OperationType.PUT)
        self.assertEqual(log_entries[0].level, LevelType.BASE)

    def test_get(self):
        self.tree.put('key', 'value')
        self.assertEqual(self.tree.get('key'), 'value')
        self.assertEqual(self.tree.get('nonexistent_key'), None)

    def test_delete(self):
        self.tree.put('key', 'value')
        self.tree.delete('key')
        log_entries = self.log.load()
        self.assertEqual(len(log_entries), 1)
        self.assertEqual(log_entries[0].operation, OperationType.DELETE)
        self.assertEqual(log_entries[0].level, LevelType.BASE)

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)