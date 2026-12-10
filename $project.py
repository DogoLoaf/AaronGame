import random
import pygame
from rpg_model import Log, Weapon, Potion, Scroll, Player, Enemy, Boss
from rpg_ui import (Button, ItemButton, HealthBar, DrawText,
                    MakeAllSprites, BACKGROUND, TILE, PANEL, WHITE,
                    GREY, GOLD, RED, GREEN)

WIDTH =960
HEIGHT =600
FPS = 60

class Game:
    def __init__(self):
        pygame.init()
        self.__Screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Dungeon Quest")
        self.__Clock = pygame.time.Clock()
        self.__BigFont = pygame.font.Font(None, 80)
        self.__Font = pygame.font.Font(None, 32)
        self.__SmallFont = pygame.font.Font(None, 26)
        self.__Sprites = MakeAllSprites()
        self.__Running = True
        self.__State = "title"
        self.__NameText = ""
        self.__Player = None
        self.__Foe = None
        self.__Floor = 1
        self.__ItemButtons = []
        self.__AttackButton = Button("Attack", 690, 380, 240, 55)
        self.__ItemsButton = Button("Items", 690, 450, 240, 55)
        self.__RunButton = Button("Run Away", 690, 520, 240, 55)
        self.__DeeperButton = Button("Go Deeper", 690, 450, 240, 55)
        self.__QuitButton = Button("QUIT", 690, 520, 240, 55)
        self.__BackButton = Button("Back", 405, 510, 150, 50)
        self.__AgainButton = Button("Play Again", 360, 430, 240, 55)
        self.__PlayerHPBar = HealthBar(60, 268, 240, 22, GREEN)
        self.__EXPBar = HealthBar(60, 296, 240, 10, GOLD)
        self.__FoeHPBar = HealthBar(660, 268, 240, 22, RED)
        self.__EnemyTurnAt = 0
        self.__PlayerFlashUntil = 0
        self.__FoeFlashUntil = 0

    def Run(self):
        while self.__Running:
            for Event in pygame.event.get():
                if Event.type == pygame.QUIT:
                    self.__Running = False
                else:
                    self.HandleEvent(Event)
            self.Update()
            self.Draw()
            pygame.display.flip()
            self.__Clock.tick(FPS)
        pygame.quit()

    def Update(self):
        if self.__State == "enemy":
            if pygame.time.get_ticks() >= self.__EnemyTurnAt:
                self.EnemyTurn()

    def HandleEvent(self, Event):
        if self.__State == "title":
            self.HandleTitle(Event)
        elif self.__State == "battle":
            self.HandleBattle(Event)
        elif self.__State == "inventory":
            self.HandleInventory(Event)
        elif self.__State == "between":
            self.HandleBetween(Event)
        elif self.__State == "gameover":
            self.HandleGameOver(Event)

    def Draw(self):
        self.DrawBackground()
        if self.__State == "title":
            self.DrawTitle()
        elif self.__State == "gameover":
            self.DrawGameOver()
        else:
            self.DrawBattle()
            if self.__State == "battle":
                self.__AttackButton.Draw(self.__Screen, self.__Font)
                self.__ItemsButton.Draw(self.__Screen, self.__Font)
                self.__RunButton.Draw(self.__Screen, self.__Font)
            elif self.__State == "enemy":
                DrawText(self.__Screen, f"{self.__Foe.GetName()} is contemplating...",
                    self.__SmallFont, GREY, 810, 470, True)
            elif self.__State == "inventory":
                self.DrawInventory()
            elif self.__State == "between":
                self.__DeeperButton.Draw(self.__Screen, self.__Font)
                self.__QuitButton.Draw(self.__Screen, self.__Font)

    def StartGame(self):
        Log.Clear()
        self.__Player = Player(self.__NameText)
        self.__Player.AddItem(Potion("Small Potion", 5, 10))
        self.__Player.AddItem(Weapon("Old Dagger", 3, 1))
        self.__Floor = 1
        self.NewBattle()

    def NewBattle(self):
        self.__Foe = self.CreateEnemy()
        Log.Add(f"Floor {self.__Floor}: {self.__Foe.GetName()} appears!")
        self.__State = "battle"

    def CreateLoot(self):
        Options = [Potion("Small Potion", 5, 10),
                   Potion("Large Potion", 12, 25),
                   Potion("Chug Jugg", 50, 200),
                   Potion("Sus Potion", 2, -10),
                   Weapon("Iron Sword", 20, 3),
                   Weapon("Battle Axe", 35, 5),
                   Weapon("Ak 47", 400, 15),
                   Weapon("Stick", 0, 0),
                   Weapon("Slippers", 10, 1),
                   
                   None]
        return random.choice(Options)

    def CreateEnemy(self):
        Floor = self.__Floor
        Bonus = Floor - 1

        Boss_Templates = [
        ("FireElemental", 40, 7, 45, 75, Weapon("Fire Ball", 0, 10)),
        ("Ogre King", 30, 5, 60, 50, Weapon("Ogre Club", 60, 8)),
        ("DragonKing", 65, 3, 90, 30, Weapon("Sharpest Fang of the Dragon King", 50, 25)),
        ("LichKing", 20, 2, 55, 33, Weapon("Eternal Lich Staff", 75, 15))
        ]

        if Floor % 5 == 0:
            Name, HP, Strength, EXP, Gold, Loot = random.choice(Boss_Templates)
            return Boss(
                Name,
                HP + Bonus * 4,
                Strength + Bonus // 2,
                EXP + Bonus * 3,
                Gold + Bonus // 2,
                Loot
            )

        Templates = [
            ("Rat", 8, 3, 6, 2, None),
            ("Goblin", 14, 4, 10, 5, None),
            ("Skeleton", 18, 5, 14, 8, None),
            ("Slime", 25, 3, 9, 0, None),
            ("Skeleton Brute", 50, 7, 15, 9, Weapon("Bone", 1, 3)),
            ("Wyvern", 35, 4, 12, 8, None),
            ("Minotaur", 25, 3, 7, 13, None),
            ("VampireBat", 12, 1, 6, 10, Potion("Vile of Draculas Blood", 10, 30))   
        ]

        Name, HP, Strength, EXP, Gold, Loot = random.choice(Templates)
        if Loot is None:
            Loot = self.CreateLoot()
        return Enemy(
            Name,
            HP + Bonus * 4,
            Strength + Bonus // 2,
            EXP + Bonus * 3,
            Gold + Bonus // 2,
            Loot
        )

    def HandleTitle(self, Event):
        if Event.type == pygame.KEYDOWN:
            if Event.key == pygame.K_RETURN and len(self.__NameText) >  0:
                self.StartGame()
            elif Event.key == pygame.K_BACKSPACE:
                self.__NameText = self.__NameText[:-1]
            elif Event.unicode.isprintable() and len(self.__NameText) < 12:
                self.__NameText += Event.unicode

    def DrawTitle(self):
        DrawText(self.__Screen, "DUNGEON QUEST", self.__BigFont, GOLD,
                 WIDTH // 2, 120, True)
        Hero = self.__Sprites["Hero"]
        self.__Screen.blit(Hero, Hero.get_rect(center=(WIDTH // 2, 260)))
        DrawText(self.__Screen, "Enter Hero's Name: ", self.__Font,
                 WHITE, WIDTH // 2, 380, True)
        Box = pygame.Rect(WIDTH // 2 - 160, 405, 320, 50)
        pygame.draw.rect(self.__Screen, PANEL, Box, border_radius=8)
        pygame.draw.rect(self.__Screen, GOLD, Box, 2, border_radius=8)
        Cursor = ""
        if (pygame.time.get_ticks() // 500) % 2 == 0:
            Cursor = "_"
        DrawText(self.__Screen, self.__NameText + Cursor, self.__Font,
                 WHITE, Box.centerx, Box.centery, True)
        DrawText(self.__Screen, "Press ENTER to begin", self.__SmallFont,
                 GREY, WIDTH // 2, 500, True)

    def HandleBattle(self, Event):
        if self.__AttackButton.IsClicked(Event):
            self.__Player.Attack(self.__Foe)
            self.__FoeFlashUntil = pygame.time.get_ticks() + 400
            self.EndPlayerTurn()
        elif self.__ItemsButton.IsClicked(Event):
            self.OpenInventory()
        elif self.__RunButton.IsClicked(Event):
            if random.randint(1, 2) == 1:
                Log.Add("You've escaped!")
                self.__State = "between"
            else:
                Log.Add("You couldn't get away!")
                self.EndPlayerTurn()

    def EndPlayerTurn(self):
        if not self.__Foe.IsAlive():
            self.WinBattle()
        else:
            self.__EnemyTurnAt = pygame.time.get_ticks() + 700
            self.__State = "enemy"

    def EnemyTurn(self):
        self.__Foe.Attack(self.__Player)
        self.__PlayerFlashUntil = pygame.time.get_ticks() + 400
        if self.__Player.IsAlive():
            self.__State = "battle"
        else:
            Log.Add(f"{self.__Player.GetName()} has fallen...")
            self.__State = "gameover"

    def WinBattle(self):
        Log.Add(f"You defeated the {self.__Foe.GetName()}!")
        self.__Player.GainEXP(self.__Foe.GetEXPReward())
        self.__Player.AddGold(self.__Foe.GetGoldReward())
        if self.__Foe.GetLoot() is not None:
            self.__Player.AddItem(self.__Foe.GetLoot())
        self.__State = "between"

    def DrawBattle(self):
        DrawText(self.__Screen, f"Floor {self.__Floor}", self.__Font,
                 GOLD, 20, 16)
        DrawText(self.__Screen, f"Gold: {self.__Player.GetGold()}",
                 self.__Font, GOLD, WIDTH - 130, 16)
        self.DrawCharacter(self.__Player, "Hero", 180, self.__PlayerHPBar,
                           self.__PlayerFlashUntil)
        self.__EXPBar.Draw(self.__Screen, self.__Player.GetEXP(),
                           self.__Player.GetEXPToNext())
        Info = (f"Lv {self.__Player.GetLevel()}   |   "
                f"{self.__Player.GetWeaponName()}")
        DrawText(self.__Screen, Info, self.__SmallFont, GREY, 180, 325, True)
        self.DrawCharacter(self.__Foe, self.__Foe.GetName(), 780,
                           self.__FoeHPBar, self.__FoeFlashUntil)
        DrawText(self.__Screen, "VS", self.__BigFont, GREY, WIDTH // 2,
                 170, True)
        self.DrawLog()

    def DrawCharacter(self, Who, SpriteName, CentreX, Bar, FlashUntil):
        Sprite = self.__Sprites[SpriteName]
        if not Who.IsAlive():
            Sprite = pygame.transform.rotate(Sprite, 90)
        Position = Sprite.get_rect(midbottom=(CentreX, 230))
        Now = pygame.time.get_ticks()
        Flashing = Now < FlashUntil
        if not Flashing or (Now // 80) % 2 == 0:
            self.__Screen.blit(Sprite, Position)
        self.__Screen.blit(Sprite, Position)
        DrawText(self.__Screen, Who.GetName(), self.__Font, WHITE, 
                 CentreX, 250, True)
        Bar.Draw(self.__Screen, Who.GetHP(), Who.GetMaxHP())
        DrawText(self.__Screen, f"{Who.GetName()}/{Who.GetMaxHP()}",
                 self.__SmallFont, WHITE, CentreX, 279, True)

    def DrawLog(self):
        Box = pygame.Rect(20, 360, 640, 220)
        pygame.draw.rect(self.__Screen, PANEL, Box, border_radius=10)
        Messages =  Log.GetRecent(7)
        for Index in range(len(Messages)):
            Colour = GREY
            if Index == len(Messages) - 1:
                Colour = WHITE
            DrawText(self.__Screen, Messages[Index], self.__SmallFont,
                     Colour, 40, 375 + Index * 28)

    def DrawInventory(self):
        Shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        Shade.fill((0, 0, 0, 160))
        self.__Screen.blit(Shade, (0, 0))
        Panel = pygame.Rect(140, 50, 680, 530)
        pygame.draw.rect(self.__Screen, PANEL, Panel, border_radius=12)
        DrawText(self.__Screen, "Inventory", self.__Font, GOLD,
                 WIDTH // 2, 85, True)
        if len(self.__ItemButtons) == 0:
            DrawText(self.__Screen, "Your bag is empty.", self.__SmallFont,
                     GREY, WIDTH // 2, 200, True)
        for ThisButton in self.__ItemButtons:
            ThisButton.Draw(self.__Screen, self.__SmallFont)
        self.__BackButton.Draw(self.__Screen, self.__Font)

    def OpenInventory(self):
        self.__ItemButtons = []
        for Index, ThisItem in enumerate(self.__Player.GetInventory()[:12]):
            Col = Index % 2
            Row = Index // 2
            X = 170 + Col * 320
            Y = 130 + Row * 60
            self.__ItemButtons.append(
                ItemButton(ThisItem, Index, X, Y, 300,50)
            )
        self.__State = "inventory"

    def HandleInventory(self, Event):
        if self.__BackButton.IsClicked(Event):
            self.__State = "battle"
            return

        for ItemButton in self.__ItemButtons:
            if ItemButton.IsClicked(Event):
                self.__Player.UseItem(ItemButton.GetIndex())
                self.__State = "battle"
                self.EndPlayerTurn()
                return

    def HandleBetween(self, Event):
        if self.__DeeperButton.IsClicked(Event):
            self.__Floor += 1
            self.NewBattle()
        elif self.__QuitButton.IsClicked(Event):
            self.__State = "gameover"

    def HandleGameOver(self, Event):
        if self.__AgainButton.IsClicked(Event):
            self.__NameText = ""
            self.__State = "title"

    def DrawGameOver(self):
        DrawText(self.__Screen, "GAME OVER", self.__BigFont, RED, 
                 WIDTH // 2, 150, True)
        Summary = [f"{self.__Player.GetName()} reached floor {self.__Floor}",
                   f"Level {self.__Player.GetLevel()}  |  "
                   f"{self.__Player.GetGold()} gold"]
        for Index in range(len(Summary)):
            DrawText(self.__Screen, Summary[Index], self.__Font, WHITE,
                     WIDTH // 2, 260 + Index * 45, True)
        self.__AgainButton.Draw(self.__Screen, self.__Font)

    def DrawBackground(self):
        self.__Screen.fill(BACKGROUND)
        for Row in range(HEIGHT // 40):
            for Col in range(WIDTH // 40):
                if (Row + Col) % 2 == 0:
                    pygame.draw.rect(self.__Screen, TILE, (Col*40, Row*40, 40, 40))

if __name__ == "__main__":
    MyGame = Game()
    MyGame.Run()
