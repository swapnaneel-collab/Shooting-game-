import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

# -------------------------------
# SCREEN
# -------------------------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter Pro")

clock = pygame.time.Clock()

# -------------------------------
# LOAD IMAGE FUNCTION
# -------------------------------
def load_image(path, size):
    img = pygame.image.load(path).convert_alpha()
    img = pygame.transform.smoothscale(img, size)
    return img

# -------------------------------
# LOAD ASSETS
# -------------------------------
player_img = load_image("assets/player.png", (90, 90))
enemy_img  = load_image("assets/enemy.png",  (65, 55))
bullet_img = load_image("assets/bullet.png", (20, 35))
explosion_img = load_image("assets/explosion.png", (60, 60))

shoot_sound = pygame.mixer.Sound("assets/shoot.wav")
shoot_sound.set_volume(0.4)

font = pygame.font.Font(None, 36)

# -------------------------------
# GAME OVER SCREEN
# -------------------------------
def game_over_screen(score):
    while True:
        screen.fill((10, 10, 30))

        title_font = pygame.font.Font(None, 72)
        text_font = pygame.font.Font(None, 40)

        game_over_text = title_font.render("GAME OVER", True, (255, 50, 50))
        score_text = text_font.render(f"Final Score: {score}", True, (255, 255, 255))
        restart_text = text_font.render("Press R to Restart", True, (200, 200, 200))
        quit_text = text_font.render("Press Q to Quit", True, (200, 200, 200))

        screen.blit(game_over_text, (WIDTH//2 - 150, HEIGHT//2 - 100))
        screen.blit(score_text, (WIDTH//2 - 120, HEIGHT//2 - 20))
        screen.blit(restart_text, (WIDTH//2 - 140, HEIGHT//2 + 40))
        screen.blit(quit_text, (WIDTH//2 - 120, HEIGHT//2 + 80))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# -------------------------------
# MAIN GAME LOOP
# -------------------------------
while True:

    # RESET GAME STATE
    player_x = WIDTH // 2
    player_y = HEIGHT - 110
    player_speed = 7

    bullets = []
    enemies = []
    explosions = []

    score = 0
    lives = 3

    start_time = pygame.time.get_ticks()

    last_shot_time = 0
    shoot_delay = 200

    running = True
    while running:
        clock.tick(60)

        elapsed = (pygame.time.get_ticks() - start_time) / 1000

        if elapsed >= 60:
            running = False

        current_time = pygame.time.get_ticks()

        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # SHOOTING
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            if current_time - last_shot_time > shoot_delay:
                center = player_x + 45

                bullets.append([center, player_y, 0, -9])
                bullets.append([center, player_y, -4, -9])
                bullets.append([center, player_y, 4, -9])

                shoot_sound.play()
                last_shot_time = current_time

        # PLAYER MOVEMENT
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        player_x = max(0, min(WIDTH - 90, player_x))

        # SPAWN ENEMIES
        if random.randint(1, 20) == 1:
            enemies.append([
                random.randint(0, WIDTH - 65),
                0,
                random.choice([-2, -1, 1, 2]),
                random.uniform(1.5, 2.5)
            ])

        # MOVE BULLETS
        for b in bullets:
            b[0] += b[2]
            b[1] += b[3]

        bullets = [b for b in bullets if 0 < b[0] < WIDTH and b[1] > 0]

        # MOVE ENEMIES
        for e in enemies:
            e[0] += e[2]
            e[1] += e[3]

            if e[0] <= 0 or e[0] >= WIDTH - 65:
                e[2] *= -1

        # REMOVE ENEMIES
        for e in enemies[:]:
            if e[1] > HEIGHT:
                enemies.remove(e)
                lives -= 1

        # COLLISION
        for b in bullets[:]:
            for e in enemies[:]:
                if (b[0] < e[0] + 55 and
                    b[0] + 20 > e[0] and
                    b[1] < e[1] + 50 and
                    b[1] + 35 > e[1]):

                    bullets.remove(b)
                    enemies.remove(e)
                    explosions.append([e[0], e[1], 0])
                    score += 1
                    break

        # PLAYER COLLISION
        for e in enemies[:]:
            if (player_x < e[0] + 55 and
                player_x + 90 > e[0] and
                player_y < e[1] + 50 and
                player_y + 90 > e[1]):

                enemies.remove(e)
                lives -= 1

        if lives <= 0:
            running = False

        # UPDATE EXPLOSIONS
        for exp in explosions[:]:
            exp[2] += 1
            if exp[2] > 20:
                explosions.remove(exp)

        # DRAW
        screen.fill((8, 10, 30))

        screen.blit(player_img, (player_x, player_y))

        for b in bullets:
            screen.blit(bullet_img, (b[0], b[1]))

        for e in enemies:
            screen.blit(enemy_img, (e[0], e[1]))

        for exp in explosions:
            size = 60 + exp[2] * 3
            temp_img = pygame.transform.smoothscale(explosion_img, (size, size))
            screen.blit(temp_img, (exp[0] - size//4, exp[1] - size//4))

        screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))
        screen.blit(font.render(f"Lives: {lives}", True, (255,255,255)), (10,40))
        screen.blit(font.render(f"Time: {int(60 - elapsed)}", True, (255,255,255)), (10,70))

        pygame.display.update()

    # GAME OVER SCREEN
    game_over_screen(score)