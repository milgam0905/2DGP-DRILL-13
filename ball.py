from pico2d import *

class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = load_image('ball21x21.png')

    def draw(self):
        self.image.draw(self.x, self.y)