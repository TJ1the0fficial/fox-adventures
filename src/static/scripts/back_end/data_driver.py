import json

import logger

class data_sender():
    _data_queue : dict = {}

    # def add_queue(key : str, value : data):
    #     Shape._data_queue

# inherit from this class to make special transferable data!
class data():
    def __init__(self):
        pass
    
    def log_data_driven(self):
        logger.log("This data has no value.")

    def to_json(self) -> str:
        return json.dumps([{data : {
                    
        }}])

    def __str__(self) -> str:
        return "basic-data"

class dummy_data(data):
    dummy : str

    def __init__(self, dummy : str = "dummy"):
        self.dummy = dummy

    def log_data_driven(self):
        logger.log("Logged Dummy Data")

    def to_json(self) -> str:
        return json.dumps({'dummy_key' : 'dummy_value'})

    def __str__(self, ) -> str:
        return "dummy-data"
