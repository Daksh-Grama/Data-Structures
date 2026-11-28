class fruits:
    def __init__(self, colour, taste, shape):
        self.colour = colour
        self.taste = taste
        self.shape = shape

    def getshape(self):
        return self.shape

    def setshape(self, newshape):
        self.shape = newshape

    def showfruit(self):
        print(f"Hello I am a fruit with {self.colour} colored, {self.shape} shape, {self.taste} taste.")

apple = fruits("red", "sweet", "round")
print(apple.getshape())
apple.showfruit()

banana = fruits("yellow", "sweet", "crescent")
banana.showfruit()
banana.setshape("cylinder")
banana.showfruit()