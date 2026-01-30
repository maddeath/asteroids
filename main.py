import pygame, constants, circleshape, player, sys
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    game_time = pygame.time.Clock()
    dt = 0
    Asteroid.containers = (asteroids, updatable, drawable)
    player.Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField()
    character = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    while True: 
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)

        for space_rock in asteroids:
            if space_rock.collides_with(character):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for shot in shots:
            for space_rock in asteroids:
                if space_rock.collides_with(shot):
                    log_event("asteroid_shot")
                    space_rock.split()
                    shot.kill()
                
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        game_time.tick(60)
        dt = game_time.tick(60) / 1000

if __name__ == "__main__":
    main()


