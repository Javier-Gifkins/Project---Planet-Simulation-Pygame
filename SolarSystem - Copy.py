import pygame
import math
pygame.init()

WIDTH, HEIGHT = 1300, 1000
FPS = 60

WHITE = (255, 255, 255) # venus
BLACK = (0, 0, 0) # space
YELLOW = (255, 255, 0) # sun
BLUE = (0, 0, 255) # earth
RED = (188, 39, 50) # mars
INDIGO = (75, 0, 130) # mercury
BEIGE = (245, 245, 220) # saturn
LIGHT_BLUE = (135, 206, 250) # uranus
DARK_CYAN = (0, 139, 139) # neptune
SIENNA = (160, 82, 45) # jupiter

PLANET_FONT = pygame.font.SysFont("comicsans", 10)

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Simulation")

class Planet:
    AU = 149.6e6 * 1000
    G = 6.67428e-11
    SCALE = 1e-10 
    TIMESTEP = 3600 * 24 # One day

    def __init__(self, x, y, radius, colour, mass, name):
        self.x = x
        self.y = y
        self.radius = radius
        self.colour = colour
        self.mass = mass
        self.name = name

        self.orbit = []
        self.sun = False
        self.distance_to_sun = 0

        self.x_vel = 0
        self.y_vel = 0

    def draw(self, win, zoom, planet_zoom):
        x = self.x * self.SCALE * zoom + WIDTH / 2
        y = self.y * self.SCALE * zoom + HEIGHT / 2
        radius = self.radius * planet_zoom # Adjust planet radius on zoom

        if len(self.orbit) > 2:
            updated_points = []
            for point in self.orbit:
                x, y = point
                x = x * self.SCALE * zoom + WIDTH / 2
                y = y * self.SCALE * zoom + WIDTH / 2
                updated_points.append((x, y))

            pygame.draw.lines(win, self.colour, False, updated_points, 0) # draw orbit path

        if not self.sun:
            if self.name == "Pluto":
                planet_text = PLANET_FONT.render(self.name, 1, WHITE)
            else:
                planet_text = PLANET_FONT.render(f"Planet {self.name}", 1, WHITE)
            win.blit(planet_text, (x - planet_text.get_width()/2 ,y - 25))
        else:
            sun_text = PLANET_FONT.render(self.name, 1, WHITE)
            win.blit(sun_text, (x - sun_text.get_width()/2, y - 30))

        pygame.draw.circle(win, self.colour, (x, y), radius)

    def attraction(self, other):
        other_x, other_y = other.x, other.y
        distance_x = other_x - self.x
        distance_y = other_y - self.y
        distance = math.sqrt(distance_x ** 2 + distance_y ** 2)

        if other.sun:
            self.distance_to_sun = distance

        force = self.G * self.mass * other.mass / distance ** 2
        theta = math.atan2(distance_y, distance_x)
        force_x = math.cos(theta) * force
        force_y = math.sin(theta) * force
        return force_x, force_y
    
    def update_position(self, planets):
        total_fx = total_fy = 0
        for planet in planets:
            if self == planet:
                continue

            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        self.x_vel += total_fx / self.mass * self.TIMESTEP
        self.y_vel += total_fy / self.mass * self.TIMESTEP

        self.x += self.x_vel * self.TIMESTEP
        self.y += self.y_vel * self.TIMESTEP

        self.orbit.append((self.x, self.y))


def main():
    run = True
    clock = pygame.time.Clock()
    zoom = 1
    planet_zoom = 1

    Sun = Planet(0, 0, 4, YELLOW, 1.98892 * 10**30, "Sun")
    Sun.sun = True

    Mercury = Planet(Planet.AU * 0.387, 0, 1, WHITE, 3.30 * 10**24, "Mercury")
    Mercury.y_vel = -47.4 * 1000

    Venus = Planet(Planet.AU * 0.723, 0, 1.8, WHITE, 4.8685 * 10**24, "Venus")
    Venus.y_vel = 35.02 * 1000

    Earth = Planet(Planet.AU, 0, 2, BLUE, 5.9742 * 10**24, "Earth")  # Moved to AU
    Earth.y_vel = 0  # Set Earth's velocity to zero

    Mars = Planet(Planet.AU * 1.524, 0, 1.6, RED, 6.39 * 10**23, "Mars")  # Adjusted distance
    Mars.y_vel = 24.077 * 1000

    Jupiter = Planet(Planet.AU * 5.20, 0, 5.7, SIENNA, 1.898 * 10**27, "Jupiter")  # Adjusted distance
    Jupiter.y_vel = 13.06 * 1000

    Saturn = Planet(Planet.AU * 9.58, 0, 4.7, BEIGE, 5.683 * 10**26, "Saturn")  # Adjusted distance
    Saturn.y_vel = 9.68 * 1000

    Uranus = Planet(Planet.AU * 19.18, 0, 3.6, LIGHT_BLUE, 8.681 * 10**25, "Uranus")  # Adjusted distance
    Uranus.y_vel = 6.82 * 1000

    Neptune = Planet(Planet.AU * 30.07, 0, 3.3, DARK_CYAN, 1.024 * 10**26, "Neptune")  # Adjusted distance
    Neptune.y_vel = -5.43 * 1000

    Pluto = Planet(Planet.AU * 39.48, 0, 1.5, WHITE, 1.303 * 10**22, "Pluto")  # Adjusted distance
    Pluto.y_vel = 4.67 * 1000



    planets = [Sun, Earth, Mars, Mercury, Venus, Jupiter, Saturn, Uranus, Neptune, Pluto]

    while run:
        clock.tick(FPS)
        WIN.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        zoom *= 2
                        planet_zoom *= 1.5  # Increase zoom level
                    elif event.key == pygame.K_DOWN:
                        zoom /= 2
                        planet_zoom /= 1.5  # Decrease zoom level

        for planet in planets:
            planet.update_position(planets)
            planet.draw(WIN, zoom, planet_zoom)

        pygame.display.update()

    pygame.quit()

main()