from asteroidfield import AsteroidField
from logger import *
from constants import *
from player import *
from asteroid import *
import pygame
from logger import log_event
import sys
from shot import *

pygame.init()

clock = pygame.time.Clock()



screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Shot.containers = (updatable, drawable, shots)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)


    
    a_field = AsteroidField()
    tri = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0

    

    

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")


        for element in drawable:

            element.draw(screen)

        updatable.update(dt)

        for thing in asteroids:
            if thing.collides_with(tri):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for thing in asteroids:
            for shot in shots:
                if thing.collides_with(shot):
                    log_event("asteroid_shot")
                    thing.split()
                    shot.kill()



        pygame.display.flip()
        
        dt = clock.tick(60) / 1000
        print(dt)

if __name__ == "__main__":
    main()

    