from attribute import AttributeTypes

class Item:
    name : str = "Dummy Item"

    attributes : dict[AttributeTypes,int]

    def __init__(self,name : str, attributes : dict[AttributeTypes,int]):
        self.name = name
        self.attributes = attributes
