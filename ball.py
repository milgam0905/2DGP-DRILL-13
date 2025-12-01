from pico2d import *
import random
import common

class Ball:
    def __init__(self):
        self.x = random.randint(50, common.court.w - 50)
        self.y = random.randint(50, common.court.h - 50)
        self.image = load_image('ball21x21.png')

    def draw(self):
        self.image.draw(self.x, self.y)