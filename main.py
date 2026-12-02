import asteroidfield
from constants import *
from logger import log_state
from logger import log_event
import pygame
from player import *
from asteroid import *
from asteroidfield import *
import sys


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version:{pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)


    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            for i in shots:
                if i.collides_with(asteroid):
                    log_event("asteroid_shot")
                    i.kill()
                    asteroid.split()

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                print(f"Player POS {player.position} Player Rad: {player.radius} Asteroid POS {asteroid.position} Asteroid Rad{asteroid.radius}")
                print(type(player), type(asteroid), player is asteroid)
                sys.exit()
        screen.fill("black")
        for i in drawable:
            i.draw(screen)
        for i in drawable:
            i.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000








if __name__ == "__main__":
    main()
