########################################
# FLAPPY BIRD USING PYGAME WITH MENU
########################################
import pygame
import random

def run_pygame_flappy():
    pygame.init()

    pygame.mixer.init()

    music_playing = False

    pygame.mixer.music.load("background.mp3")


    WIDTH, HEIGHT = 400, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 48)

    background = pygame.image.load("game-background.jpg")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))

    # Load the clock sprite
    clock_sprite = pygame.image.load("clock.png").convert_alpha()  # convert_alpha keeps transparency
    clock_sprite = pygame.transform.scale(clock_sprite, (50, 50))  # scale to desired size


    # Game states
    MENU = 0
    GAME = 1
    GAME_OVER = 2
    state = MENU

    # Constants
    gravity = 0.5
    jump = -8
    pipe_width = 60
    pipe_gap = 150
    pipe_speed = 3

    # Declare the variables in the enclosing scope so `nonlocal` can bind to them
    bird_x = 50
    bird_y = HEIGHT // 2
    bird_speed = 0

    pipe_x = WIDTH
    pipe_top = random.randint(50, HEIGHT - pipe_gap - 50)

    # Bird + pipe variables reset function
    def reset_game():
        nonlocal bird_x, bird_y, bird_speed
        nonlocal pipe_x, pipe_top

        bird_x, bird_y = 50, HEIGHT // 2
        bird_speed = 0

        pipe_x = WIDTH
        pipe_top = random.randint(50, HEIGHT - pipe_gap - 50)

    # Initialize positions (ensure proper starting values)
    reset_game()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                # Start game
                if state == MENU and event.key == pygame.K_SPACE:
                    reset_game()
                    state = GAME
                    if not music_playing:
                        pygame.mixer.music.play(-1)  # -1 = loop indefinitely
                        music_playing = True

                # Flap in game
                elif state == GAME and event.key == pygame.K_SPACE:
                    bird_speed = jump

                # Restart after death
                elif state == GAME_OVER and event.key == pygame.K_SPACE:
                    reset_game()
                    state = GAME
                    if not music_playing:
                        pygame.mixer.music.play(-1)  # -1 = loop indefinitely
                        music_playing = True

        # --- MENU STATE ---
        if state == MENU:
            screen.blit(background, (0, 0))
            text = font.render("Press SPACE to Start", True, (255, 255, 255))
            # center text
            rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(text, rect)
            pygame.display.flip()
            clock.tick(60)
            continue

        # --- GAME STATE ---
        if state == GAME:
            
            # Physics
            bird_speed += gravity
            bird_y += bird_speed

            # Move pipes
            pipe_x -= pipe_speed
            if pipe_x < -pipe_width:
                pipe_x = WIDTH
                pipe_top = random.randint(50, HEIGHT - pipe_gap - 50)

            # Collision
            bird_rect = pygame.Rect(bird_x - 25, bird_y - 25, 50, 50)

            pipe_rect_top = pygame.Rect(pipe_x, 0, pipe_width, pipe_top)
            pipe_rect_bottom = pygame.Rect(pipe_x, pipe_top + pipe_gap, pipe_width, HEIGHT - (pipe_top + pipe_gap))
            
            if bird_rect.colliderect(pipe_rect_top) or bird_rect.colliderect(pipe_rect_bottom) or bird_y < 0 or bird_y > HEIGHT:
                state = GAME_OVER


            # DRAW GAME
            screen.blit(background, (0, 0))

            screen.blit(clock_sprite, (bird_x - 25, bird_y - 25))  # subtract half width/height to center

            pygame.draw.rect(screen, (139, 0, 0), (pipe_x, 0, pipe_width, pipe_top))

            bottom_height = HEIGHT - (pipe_top + pipe_gap)
            pygame.draw.rect(screen, (139, 0, 0),
                             (pipe_x, pipe_top + pipe_gap, pipe_width, bottom_height))

            pygame.display.flip()
            clock.tick(60)
            continue

        # --- GAME OVER STATE ---
        if state == GAME_OVER:
            pygame.mixer.music.stop()
            music_playing = False
            screen.fill((0, 0, 0))
            text = font.render("Game Over", True, (255, 0, 0))
            text2 = font.render("Press SPACE", True, (255, 255, 255))

            rect1 = text.get_rect(center=(WIDTH//2, HEIGHT//2 - 30))
            rect2 = text2.get_rect(center=(WIDTH//2, HEIGHT//2 + 30))

            screen.blit(text, rect1)
            screen.blit(text2, rect2)

            pygame.display.flip()
            clock.tick(60)
            continue

    pygame.quit()

if __name__ == "__main__":
    run_pygame_flappy()
