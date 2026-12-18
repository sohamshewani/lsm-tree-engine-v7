class LSMTreeError(Exception):
    pass

class InvalidKeyError(LSMTreeError):
    pass

class InvalidValueError(LSMTreeError):
    pass

class WriteConflictError(LSMTreeError):
    pass
