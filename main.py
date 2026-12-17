import pygame
pygame.init()

# Fenster
RESOLUTION = (WIDTH,HEIGHT) = (1024, 768) # Breite, Hoehe in Pixel
fenster = pygame.display.set_mode(RESOLUTION)
pygame.init()

# Player
w, h= 200, 200
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)


# Game loop
while True: 

    # 1. Ereignisse: Wurde das Fenster geschlossen?
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            exit()
            
    # Rendern
    fenster.fill((255, 255, 255))
    pygame.draw.rect(fenster, (0, 255, 200), player)
    pygame.display.flip()

