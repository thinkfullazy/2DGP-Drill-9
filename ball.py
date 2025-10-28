from pico2d import *

import game_world


class Ball:
    image = None
    def __init__(self, x = 400 , y = 300, velocity = 10):
        if Ball.image is None:
            Ball.image = load_image('ball21x21.png')
        self.x = x
        self.y = y
        self.velocity = velocity
    def update(self):
        self.x += self.velocity
        if self.x < self.image.w or self.x > 800 - self.image.w:
            game_world.remove_object(self)
    def draw(self):
        self.image.draw(self.x, self.y)

