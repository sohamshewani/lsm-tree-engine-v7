from enum import Enum

class KeyValueType(Enum):
    STRING = 'string'
    INTEGER = 'integer'
    BLOB = 'blob'


class OperationType(Enum):
    PUT = 'put'
    DELETE = 'delete'


class LevelType(Enum):
    BASE = 'base'
    MERGED = 'merged'
