
import math
from dataclasses import dataclass
import pygame

WIDTH, HEIGHT = 1024, 600
SKY_COLOR = (135, 240, 255)
GRASS_COLOR = (128, 255, 100)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
GROUND_LEVEL = HEIGHT - (GRASS_HEIGHT // 2)
#Change: Added runway
RUNWAY_TOP = GRASS_TOP + 25
RUNWAY_BOTTOM = GRASS_HEIGHT - 50
RUNWAY_RECTANGLE = (0, RUNWAY_TOP, WIDTH, RUNWAY_BOTTOM)
#Change: dashed runway, needed Claude's help with drawing/spacing them
DASH_WIDTH = 50
DASH_HEIGHT = 6
DASH_Y = RUNWAY_TOP + RUNWAY_BOTTOM // 2 - DASH_HEIGHT // 2  
DASH_SPACING = 173
TREE_SPACING = 173
CLOUD_SPACING = 500
MAX_PLANE_SPEED = 23
CRUISING_ALTITUDE = 50

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Plane Landing")
clock = pygame.time.Clock()


@dataclass
class Plane:
    x: int
    y: int
    state: str = "flying"
    speed: int = MAX_PLANE_SPEED
    rotation: int = 0
    color: tuple = (100, 100, 100)

    def draw(self):
        base_coords = [
            (-16, 0), (-13, 2), (-15, 7), (-12, 7), (-8, 2), (-1, 2),
            (-6, 6), (-5, 6), (8, 2), (16, 2), (19, -2), (8, -2),
            (-5, -8), (-6, -8), (-1, -2), (-13, -2)]
        rotated = base_coords if self.rotation == 0 else [
            (x * math.cos(self.rotation) - y * math.sin(self.rotation),
             x * math.sin(self.rotation) + y * math.cos(self.rotation))
            for x, y in base_coords]
        coords = [(WIDTH//2 + 4*x, self.y - 4*y) for x, y in rotated]
        pygame.draw.polygon(screen, self.color, coords)

 

    def move(self):
        if self.state != "stopped":
            self.x += self.speed % TREE_SPACING
        if self.state == "flying":
            pass
        elif self.state == "descending":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.color = (255, 0, 0)  
                self.speed = 0
                self.y = GROUND_LEVEL
        elif self.state == "landing":
            self.y += self.speed * 0.1
            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.y = GROUND_LEVEL
        elif self.state == "touching":
            pass
        elif self.state == "down":
            pass
        elif self.state == "braking":
            self.speed -= 0.1
            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"
        elif self.state == "starting":
            self.y = GROUND_LEVEL 
            self.speed += 0.1
            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED
        elif self.state == "rising":
            self.y -= self.speed * 0.1
            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0


plane = Plane(0, y=CRUISING_ALTITUDE)


def draw_tree(x, y):
    pygame.draw.rect(screen, (139, 69, 19), (x-5, y-20, 10, 20))
    pygame.draw.polygon(screen, (0, 128, 0), [(x-30, y-20), (x+30, y-20), (x, y-100)])

#Change: added clouds
def draw_cloud(x, y):
    pygame.draw.polygon(screen, (255, 255, 255), [(x,y), (x + 40, y - 40), (x + 80, y), (x + 120, y - 20), (x + 160, y), (x + 120, y + 40), (x + 80, y + 60), (x + 40, y + 40), (x, y + 40)])   

#Change: made clouds appear at random heights (originally tried using randomint but needed Claude's help so got this)
def cloud_height(index):
    return 100 + (index * 7919) % 200

def draw_scene():
    if plane.state != "stopped":
        screen.fill(SKY_COLOR)
        pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)
        pygame.draw.rect(screen, (0, 0, 0), RUNWAY_RECTANGLE)
        d = int((plane.x - 80) // DASH_SPACING)
        while True:
            dash_x = d * DASH_SPACING - plane.x
            if dash_x > WIDTH:
                break
            pygame.draw.rect(screen, (255, 255, 0), (dash_x, DASH_Y, DASH_WIDTH, DASH_HEIGHT))
            d += 1
        i = int((plane.x - 80) // CLOUD_SPACING)  
        while True:
            cloud_x = i * CLOUD_SPACING - plane.x
            if cloud_x > WIDTH:
                break
            draw_cloud(cloud_x, cloud_height(i))
            i += 1
        
        x = -plane.x
        while x < WIDTH:
            draw_tree(x, GRASS_TOP)
            x += TREE_SPACING
        plane.draw()
        plane.move()
    clock.tick(60)
    pygame.display.flip()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN and plane.state == "flying":
                plane.rotation = -0.2
                plane.state = "descending"
            elif event.key == pygame.K_UP and plane.state == "descending":
                plane.rotation = 0.2
                if plane.y <= GROUND_LEVEL - 100:
                    plane.state = "rising"
                else:
                    plane.state = "landing"
            elif event.key == pygame.K_DOWN and plane.state == "touching":
                plane.rotation = 0
                plane.state = "down"
            elif event.key == pygame.K_LEFT and plane.state == "down":
                plane.state = "braking"
            #Change: made the left arrow break the plane instead of the return key to make the controls more intuitive    
            elif event.key == pygame.K_RIGHT and plane.state == "stopped":
                plane.state = "starting"
            elif event.key == pygame.K_UP and plane.state == "starting" \
                    and plane.speed == MAX_PLANE_SPEED:
                plane.rotation = 0.1
                plane.state = "rising"
    draw_scene()