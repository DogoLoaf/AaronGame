import pygame
from rpg_ui import (MakeAllSprites, MakeSprite, DrawText,
                    BACKGROUND, WHITE)

pygame.init()
Screen = pygame.display.set_mode((960, 600))
Clock = pygame.time.Clock()
Font = pygame.font.Font(None, 30)
Sprites = MakeAllSprites()
Running = True

while Running:
    for Event in pygame.event.get():
        if Event.type == pygame.QUIT:
            Running = False
    Screen.fill(BACKGROUND)
    X = 100
    for Name in Sprites:
        Image = Sprites[Name]
        Screen.blit(Image, Image.get_rect(midbottom=(X, 300)))
        DrawText(Screen, Name, Font, WHITE, X, 330, True)
        X += 190
    pygame.display.flip()
    Clock.tick(60)

pygame.quit()
