from enum import IntEnum

class TaskStatus(IntEnum):
    PENDING = 1
    IN_PROGRESS = 2
    COMPLETED = 3
    DELETED = 4
    ON_HOLD = 5
