class Filter:
    def __init__(self):
        self.blocked = []

    def filter(self, sequence):
        return filter(lambda x: x not in self.blocked, sequence)


class SPAMFilter(Filter):  # SPAMFilter is a subclass of Filter
    def __init__(self):  # Overrides __init__ method from Filter superclass
        self.blocked = ["SPAM"]
