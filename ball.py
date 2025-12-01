from pico2d import *
import random
import common
import game_world


class Ball:
    def __init__(self):
        self.x = random.randint(50, common.court.w - 50)
        self.y = random.randint(50, common.court.h - 50)
        self.image = load_image('ball21x21.png')

    def draw(self):
        # self.image.draw(self.x, self.y)
        self.image.draw(self.x - common.court.window_left, self.y - common.court.window_bottom)

    def update(self):
        pass

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        if group == 'boy:ball':
            game_world.remove_object(self)

