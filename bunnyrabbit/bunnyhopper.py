import pygame, sys, random
from pygame.locals import *

# initalize pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# define images
bunny_image = pygame.image.load("bunnysprite.png").convert_alpha()
bunny_image_scaled = pygame.transform.scale(bunny_image, (50, 50))
facing_right = True 

carrot_image = pygame.image.load("Carrot.png").convert_alpha()

winscreen = pygame.image.load("winscreen.png").convert_alpha()



# Define colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (150, 100, 30)
GREEN = (100, 200, 100)
ORANGE = (255, 165, 0)
SKY = (100, 200, 255)

# level building
levels = {
    1: {
        "platforms": [
            pygame.Rect(0, 500, 350, 100),
            pygame.Rect(200, 400, 150, 100),
            pygame.Rect(450, 300, 100, 400)
        ],
        "grass": [
            pygame.Rect(0, 490, 350, 200),
            pygame.Rect(200, 390, 150, 200),
            pygame.Rect(450, 290, 100, 400)
        ],
        "carrot": pygame.Rect(490, 260, 20, 40)
    },
    2: {
        "platforms": [
            pygame.Rect(0, 500, 100, 100),
            pygame.Rect(100, 400, 120, 300),
            pygame.Rect(390, 360, 140, 300),
            pygame.Rect(680, 290, 120, 500)
        ],   
        "grass": [
            pygame.Rect(0, 490, 100, 105),
            pygame.Rect(100, 390, 120, 300),
            pygame.Rect(390, 350, 140, 300),
            pygame.Rect(680, 280, 120, 300)
        ],
        "carrot": pygame.Rect(735, 250, 20, 40)
    },
    3: {
            "platforms": [
            pygame.Rect(0, 500, 100, 100),
            pygame.Rect(700, 500, 100, 100),
            pygame.Rect(375, 400, 50, 90),
        ],   
        "grass": [
            pygame.Rect(0, 490, 100, 100),
            pygame.Rect(700, 490, 100, 100),
            pygame.Rect(375, 390, 50, 90)
        ],
        "carrot": pygame.Rect(740, 460, 20, 40)
    },
    4: {
        "platforms":[],
        "grass":[],
        "carrot": pygame.Rect(0, 0, 0, 0)
    }
}

bunny_rect = pygame.Rect(50, 100, 50, 50)  # Bunny object
movingPlatform =  pygame.Rect(110, 500, 100, 20) #mplatform
movingGrass = pygame.Rect(110, 490, 100, 20) #mgrass



# init variables
bunny_vel_y = 0
on_ground = False

currentLevel = 1

platforms = levels[currentLevel]["platforms"]
carrot = levels[currentLevel]["carrot"]
grass = levels[currentLevel]["grass"]

platform_min_x = 110
platform_max_x = 590
platform_vel_x = 4


# next level function
def nextLevel():
    "goes to the next level"
    global currentLevel # define level
    global platforms
    global grass
    global carrot
    global bunny_vel_y
    currentLevel += 1
    platforms = levels[currentLevel] ["platforms"]
    grass = levels[currentLevel] ["grass"]
    carrot = levels[currentLevel] ["carrot"]
    # bunny stuff
    bunny_vel_y = 0
    bunny_rect.x = 50
    bunny_rect.y = -100

    

def main():
    global bunny_vel_y
    global carrot
    global on_ground
    global platforms
    global grass
    global platform_min_x
    global platform_max_x
    global platform_vel_x
    global facing_right

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # mplatform logic
        if(currentLevel == 3):
                # move the platform
            movingPlatform.x += platform_vel_x
            movingGrass.x += platform_vel_x
            if movingPlatform.x < platform_min_x or movingPlatform.x > platform_max_x:
                platform_vel_x *= -1

        # movement
        keys = pygame.key.get_pressed()

        # horizontal
        x_vel = 0
        if keys[pygame.K_LEFT]:
           x_vel = -5
           facing_right = False
        if keys[pygame.K_RIGHT]:
           x_vel = 5
           facing_right = True

        bunny_rect.x += x_vel

        # horizontal collision
        for platform in platforms:
            if bunny_rect.colliderect(platform):
                if x_vel > 0:
                    bunny_rect.right = platform.left
                elif x_vel < 0:
                    bunny_rect.left = platform.right

        # grav
        bunny_vel_y += 1  # Gravity strength
        bunny_rect.y += bunny_vel_y

        # vert collision
        on_ground = False
        for platform in platforms:

            if bunny_rect.colliderect(platform):
                if bunny_vel_y >= 0 and bunny_rect.bottom - bunny_vel_y <= platform.top:
                    bunny_rect.bottom = platform.top
                bunny_vel_y = 0
                on_ground = True

        # moving platform y collision
        if bunny_vel_y > 0 and bunny_rect.bottom > movingPlatform.top and \
        bunny_rect.top < movingPlatform.top and \
        bunny_rect.right > movingPlatform.left and bunny_rect.left < movingPlatform.right:
            bunny_rect.bottom = movingPlatform.top
            bunny_vel_y = 0
            on_ground = True

        # carrot touch
        if bunny_rect.colliderect(carrot):
            nextLevel()

        # Jump
        if keys[pygame.K_UP] and on_ground:
            bunny_vel_y = -15  # Jump strength

        # is the bunny dead
        if bunny_rect.y > 700:
            bunny_rect.y = -100
            bunny_rect.x = 50

        # draw or whatever
        carrot = levels[currentLevel]["carrot"]

        screen.fill(SKY)       

        for grasspart in grass:
            pygame.draw.rect(screen, GREEN, grasspart)

        for platform in platforms:
            pygame.draw.rect(screen, BLUE, platform)

        if currentLevel == 3:
            pygame.draw.rect(screen, GREEN, movingGrass)
            pygame.draw.rect(screen, BLUE, movingPlatform) # moving platform parts

        # pygame.draw.rect(screen, RED, bunny_rect)  # Bunny

        image_x = bunny_rect.x
        image_y = bunny_rect.bottom - 50
        if facing_right:
            screen.blit(bunny_image_scaled, (image_x, image_y))
        else:
            flipped_image = pygame.transform.flip(bunny_image_scaled, True, False)
            screen.blit(flipped_image, (image_x, image_y))

        # pygame.draw.rect(screen, ORANGE, carrot)  # Carrot
        carrotimage_x = carrot.x + (50 - 48) // 2
        carrotimage_y = carrot.y + (35 - 48) // 2
        screen.blit(carrot_image, (carrotimage_x, carrotimage_y))

        if currentLevel == 4:
            screen.blit(winscreen, (0, 0))

        # Update display
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
