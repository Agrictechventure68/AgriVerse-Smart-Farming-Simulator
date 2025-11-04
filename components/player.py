class Player:
    def _init_(self, name):
        self.name = name
        self.eco_points = 0

    def add_points(self, points):
        self.eco_points += points