import pygame
from dataclasses import dataclass

pygame.init()

WIDTH = 1024
HEIGHT = 1024
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


@dataclass
class BouncingBall:
    pos: tuple = (0, 0)
    velocity: tuple = (1, 1)
    radius: int = 1
    color: tuple = (255, 0, 0)
    def __post_init__(self):
        if len(self.pos) != 2 or len(self.velocity) != 2:
            raise ValueError
        for num in self.pos + self.velocity:
            if not (0 <= num <= 1000):
                raise ValueError
        if not (0 < self.radius <= 100):
            raise ValueError
        if len(self.color) != 3:
            raise ValueError
        for num in self.color:
            if not (0 <= num <= 255):
                raise ValueError
    def move(self):
        x, y = self.pos
        dx, dy = self.velocity
        self.pos = (x + dx, y + dy)
    def bounce(self, height, width):
        x, y = self.pos
        dx, dy = self.velocity

        if x + self.radius > width:
            x = width - self.radius 
            dx = -abs(dx)
        elif x - self.radius <= 0:
            x = self.radius 
            dx = abs(dx)

        if y + self.radius > height:
            y = height - self.radius
            dy = -abs(dy)
        elif y - self.radius <= 0:
            y = self.radius 
            dy = abs(dy)

        self.pos = x, y
        self.velocity = dx, dy

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, self.pos, self.radius)


balls = []


def draw_scene():
    screen.fill((0, 0, 0))
    for ball in balls:
        ball.draw(screen)
    pygame.display.flip()


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # new ball appears where you click
            balls.append(BouncingBall(pos=event.pos, radius=20, velocity=(10, 10)))

    for ball in balls:
        ball.move()
        ball.bounce(WIDTH, HEIGHT)

    draw_scene()
    clock.tick(60)   # cap at 60 frames per second

pygame.quit()