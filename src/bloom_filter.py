import os
import hashlib
from .types import KeyValueType
from .exceptions import InvalidKeyError

class BloomFilter:
    def __init__(self, size, hash_count):
        self.size = size
        self.hash_count = hash_count
        self.bit_array = [False] * self.size

    def add(self, key):
        if not isinstance(key, str):
            raise InvalidKeyError('Key must be a string')
        for i in range(self.hash_count):
            index = self._hash_function(key, i)
            self.bit_array[index] = True

    def contains(self, key):
        if not isinstance(key, str):
            raise InvalidKeyError('Key must be a string')
        for i in range(self.hash_count):
            index = self._hash_function(key, i)
            if not self.bit_array[index]:
                return False
        return True

    def _hash_function(self, key, i):
        # Implement a hash function
        return int(hashlib.sha256((key + str(i)).encode()).hexdigest(), 16) % self.size