if len(self.orbit) > 2:
            updated_points = []
            for point in self.orbit:
                x, y = point
                x = x * self.SCALE + WIDTH / 2
                y = y * self.SCALE + WIDTH / 2
                updated_points.append((x, y))

            pygame.draw.lines(win, self.colour, False, updated_points, 2)


    jupiter = Planet(Planet.AU * 5.20 ,0,10, SIENNA, 1.898 * 10**27)
    jupiter.y_vel = 47.160 * 1000

    saturn = Planet(Planet.AU * 9.58 ,0 ,10, BEIGE, 5.683 * 10**26)
    saturn.y_vel = 34.920 * 1000

    uranus = Planet(Planet.AU * 19.18 ,0, 10 , LIGHT_BLUE ,8.681 * 10**25)
    uranus.y_vel = 24.480 * 1000

    neptune = Planet(Planet.AU * 30.07 ,0, 10, DARK_CYAN, 1.024 * 10**26)
    neptune.y_vel = 19.440 * 1000

if not self.sun:
            distance_text = DISTANCE_FONT.render(f"{round(self.distance_to_sun)}Km", 1, WHITE)
            win.blit(distance_text, (x - distance_text.get_width()/2 ,y + 5))