import pygame
from rpg_model import Log, Weapon, Potion, Player, Enemy
from rpg_ui import (Button, ItemButton, HealthBar, DrawText,
                    BACKGROUND, WHITE, GREY, RED)

pygame.init()
Screen = pygame.display.set_mode((960, 600))
Clock = pygame.time.Clock()
Font = pygame.font.Font(None, 32)
SmallFont = pygame.font.Font(None, 26)

Hero = Player("Alex")
Rat = Enemy("Rat", 8, 3, 6, 2, None)
RatBar = HealthBar(80, 80, 300, 24, RED)
AttackButton = Button("Attack", 80, 140, 200, 55)
Items = [Weapon("Iron Sword", 20, 3), Potion("Small Potion", 5, 10)]
ItemButtons = []
for Index in range(len(Items)):
    ItemButtons.append(ItemButton(Items[Index], Index, 500, 80 + Index * 65, 380, 50))
Running = True

while Running:
    for Event in pygame.event.get():
        if Event.type == pygame.QUIT:
            Running = False
        elif AttackButton.IsClicked(Event):
            Hero.Attack(Rat)
    Screen.fill(BACKGROUND)
    DrawText(Screen, f"Rat: {Rat.GetHP()}/{Rat.GetMaxHP()}", Font, WHITE, 80, 45)
    RatBar.Draw(Screen, Rat.GetHP(), Rat.GetMaxHP())
    AttackButton.Draw(Screen, Font)
    for ThisButton in ItemButtons:
        ThisButton.Draw(Screen, SmallFont)
    Messages = Log.GetRecent(5)
    for Index in range(len(Messages)):
        DrawText(Screen, Messages[Index], SmallFont, GREY, 80, 300 + Index * 30)
    pygame.display.flip()
    Clock.tick(60)

pygame.quit()
