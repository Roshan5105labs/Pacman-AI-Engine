import pygame


FPS = 60
BLACK = (0, 0, 0)

pygame.init()
clock = pygame.time.Clock() 

info = pygame.display.Info()
screen_width, screen_height = info.current_w, info.current_h

screen = pygame.display.set_mode((640, 640), pygame.RESIZABLE)

fullscreen = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                fullscreen = not fullscreen
                if fullscreen:
                    
                    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                else:
                    screen = pygame.display.set_mode((640, 640), pygame.RESIZABLE)

    screen.fill(BLACK) 
    
    # [YOUR MAZE DRAWING FUNCTION WILL GO HERE]
    
    pygame.display.flip()  


    clock.tick(FPS)  

pygame.quit()

