class MobileCodePresenter:
    def __init__(self, data):
        self.data = data

    def as_dict(self):
        return {
            "code": self.data
        }
