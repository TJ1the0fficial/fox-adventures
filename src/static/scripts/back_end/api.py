

class Api:
    _last_data_driven : str = "no-data"

    def get_last_data_driven() -> str:
        return _last_data_driven