import unittest
from .bloom_filter import BloomFilter, LogEntry


class TestBloomFilter(unittest.TestCase):
    def test_add(self):
        bloom_filter = BloomFilter(100, 2)
        bloom_filter.add('key')
        self.assertTrue(bloom_filter.contains('key'))

    def test_invalid_key(self):
        bloom_filter = BloomFilter(100, 2)
        with self.assertRaises(InvalidKeyError):
            bloom_filter.add(123)

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)