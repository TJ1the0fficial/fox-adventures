from character import Character
from attribute import AttributeTypes

class Effect:
    name : str = "effect?"

    _attributes : dict[AttributeTypes,int]
    _turns : int
    _final_turn : int

    def __init__(self,attributes : dict[AttributeTypes,int], turns : int, current_turn : int):
        self._attributes = attributes
        self._turns = turns
        self._final_turn = current_turn - turns

    def __str__(self):
        return self.name

    def has_ran_out(self,current_turn : int) -> bool:
       return current_turn > self._final_turn
