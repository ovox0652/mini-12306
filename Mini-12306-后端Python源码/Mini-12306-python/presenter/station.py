class StationPresenter:
    def __init__(self, data):
        self.data = data

    def as_dict(self):
        return {
            "id": self.data.id,
            "name": self.data.name,
            "pinyin": self.data.pinyin,
        }
