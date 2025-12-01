from pico2d import *
import random
import common

class Ball:
    def __init__(self, x, y):
        self.x = random.randint(50, common.court.width - 50)
        self.y = random.randint(50, common.court.height - 50)
        self.image = load_image('ball21x21.png')

    def draw(self):
        self.image.draw(self.x, self.y)