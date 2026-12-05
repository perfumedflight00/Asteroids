import pygame
import constants
import circleshape
import player
import asteroidfield
import asteroid
import sys
import shot
from logger import log_event


from logger import log_state

def main():
    print(f"Starting Asteroids") # with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable, )
    shot.Shot.containers = (shots, updatable, drawable)

    player.Player.containers = (updatable, drawable)
    the_player = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    asteroid_field = asteroidfield.AsteroidField()

    running = True
    dt = 0.0
    while running:
        log_state()
        clock = pygame.time.Clock()
        dt = clock.tick(60) / 1000
        screen.fill("black")
        updatable.update(dt) # Alle Objekte updaten

        for ast in asteroids:
            if ast.collides_with(the_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for s in shots:
            for ast in asteroids:
                if s.collides_with(ast):
                    log_event("asteroid_shot")
                    s.kill()
                    ast.split()

        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit() # Properly close pygame when the loop ends

        

if __name__ == "__main__":
    main()
