from enum import Enum

from attribute import AttributeTypes

class _Basic:
    index : int = 1

    attributes : dict[AttributeTypes,int]

class _Dummy(_Basic):
    index = 1

    # plus 1 damage to dummies :)
    attributes = {
        AttributeTypes.DAMAGE : 1
    }

class Role(Enum):
    BASIC = _Basic
    DUMMY = _Dummy
