import os
import pygame
from Apple import Apple
from Bomb import Bomb
from Banana import Banana
from Orange import Orange

#Variable Setup
pygame.init()
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Falling Apple & Bomb Clicker")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

#Game-Objects
apples = [Apple(screen_width, screen_height) for _ in range(2)] #change the number here for more objects
bombs = [Bomb(screen_width, screen_height) for _ in range(5)]
bananas = [Banana(screen_width, screen_height) for _ in range(2)]
oranges = [Orange(screen_width, screen_height) for _ in range(1)]

#Game Variables
score = 0
last_score_change = 0
score_flash_timer = 0
running = True
high_score = 0 # will be read from file
game_duration = 60 # game timer
start_ticks = pygame.time.get_ticks()

#highscore-file loading
HS_FILE = "highscore.txt"
if not os.path.exists(HS_FILE):
    with open(HS_FILE, "w") as f:
        f.write("0")
else:
    with open(HS_FILE, "r") as f:
        high_score = int(f.read())

#score function that gets called everytime the score is edited
# easier event handling
def update_score(amount):
    global score, last_score_change, score_flash_timer
    score += amount
    last_score_change = amount
    score_flash_timer = pygame.time.get_ticks()

def object_click(obj, amount):
    if obj.is_clicked(pygame.mouse.get_pos()):
        update_score(amount)
        return True
    return False

def spawn_objects():
    for i, apple in enumerate(apples):
        if apple.rect.top > screen_height: # could use bottom to track objects like in the real game
            update_score(-1) # damage for losing fruit
            apples[i] = Apple(screen_width, screen_height)
        elif apple.clicked:
            apples[i] = Apple(screen_width, screen_height)

    for i, bomb in enumerate(bombs):
        if bomb.rect.top > screen_height:
            bombs[i] = Bomb(screen_width, screen_height)
        elif bomb.clicked:
            update_score(-4)
            bombs[i] = Bomb(screen_width, screen_height)

    for i, banana in enumerate(bananas):
        if banana.rect.top > screen_height:
            update_score(-2)
            bananas[i] = Banana(screen_width, screen_height)
        elif banana.clicked:
            bananas[i] = Banana(screen_width, screen_height)

    for i, orange in enumerate(oranges):
        if orange.rect.top > screen_height:
            update_score(-3)
            oranges[i] = Orange(screen_width, screen_height)
        elif orange.clicked:
            oranges[i] = Orange(screen_width, screen_height)

#call in main, draws and updates objects
def draw_objects():
    for apple in apples:
        apple.update()
        apple.draw(screen)
    for bomb in bombs:
        bomb.update()
        bomb.draw(screen)
    for banana in bananas:
        banana.update()
        banana.draw(screen)
    for orange in oranges:
        orange.update()
        orange.draw(screen)

def click_handler():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            endgame()
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE: #Escape closes game
            endgame()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            clicked = False #important for preventing double clicks
            for obj in apples:
                if not clicked and object_click(obj, 1):
                    clicked = True
            for obj in bananas:
                if not clicked and object_click(obj, 2):
                    clicked = True
            for obj in oranges:
                if not clicked and object_click(obj, 3):
                    clicked = True
            for obj in bombs:
                if not clicked and object_click(obj, -10):
                    clicked = True

def get_score_color():
    flash_duration = 200
    current_time = pygame.time.get_ticks()
    if current_time - score_flash_timer < flash_duration:
        if last_score_change > 0:
            return (0, 255, 0) #Green
        elif last_score_change < 0:
            return (255, 0, 0) #Red
    return (0, 0, 0) #White

def endgame():
    global running
    running = False
    print("Game Over!\nYour score was: " + str(score))

    if score > high_score:
        with open(HS_FILE, "w") as f:
            f.write(str(score))

# main game loop
while running:
    screen.fill((139, 69, 19))

    time_passed = (pygame.time.get_ticks() - start_ticks) // 1000
    time_left = game_duration - time_passed

    if time_left < 0 or score < 0:
        endgame()

    click_handler()
    draw_objects()
    spawn_objects()

    score_color = get_score_color()
    score_text = font.render(f"Score: {score}", True, score_color) # color for point-flickering
    high_score_text = font.render(f"High Score: {high_score}", True, (0, 200, 0))
    timer_text = font.render(f"Time Left: {time_left}", True, (255, 0, 0))

    # could be seperate function
    screen.blit(score_text, (10, 10))
    screen.blit(high_score_text, (10, 50))
    screen.blit(timer_text, (screen_width - 200, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
