from enum import Enum


class Role(str, Enum):
    FARMER = "farmer"
    AGRONOMIST = "agronomist"
    ADMIN = "admin"
    AUDITOR = "auditor"
