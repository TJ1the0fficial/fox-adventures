class Data:
    def __init__(self):
        pass

    def __str__(self): #type: ignore
        return "data"

    def get_json(self) -> str:
        return "{"+ f"dummy : {"dummy"}" + "}"

class DummyData(Data):
    dummy : str = "dummy"

    def __init__(self, dummy : str):
        self.dummy = dummy

    def __str__(self): #type: ignore
        return "dummy_data"

    def get_json(self) -> str:
        return "{" + f"dummy : {self.dummy}" + "}"

print(f"Data : {DummyData("Hello World!")}")
