import unittest
from .log import LogEntry, Log

class TestLog(unittest.TestCase):
    def test_log_entry(self):
        entry = LogEntry('key', 'value', 'put', 'base')
        self.assertEqual(entry.key, 'key')
        self.assertEqual(entry.value, 'value')
        self.assertEqual(entry.operation, 'put')
        self.assertEqual(entry.level, 'base')

    def test_log_append(self):
        log = Log('test_logs')
        log.append(LogEntry('key', 'value', 'put', 'base'))
        self.assertTrue(os.path.exists(os.path.join('test_logs', 'log_1672500000.0.txt')))

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)