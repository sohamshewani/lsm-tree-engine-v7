import unittest
from .wal import WriteAheadLog, LogEntry


class TestWriteAheadLog(unittest.TestCase):
    def test_append(self):
        wal = WriteAheadLog('test_logs')
        entry = LogEntry('key', 'value', 'put', 'base')
        wal.append(entry)
        self.assertTrue(os.path.exists(os.path.join('test_logs', 'wal_1672500000.0.txt')))

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)