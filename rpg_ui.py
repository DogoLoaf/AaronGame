import pygame
BACKGROUND = (24, 22, 38)
TILE = (30, 26, 46)
PANEL = (44, 40, 70)
WHITE = (240, 238, 245)
GREY = (140, 135, 165)
DARK_GREY = (60, 58, 75)
GOLD = (232, 163, 61)
RED = (201, 72, 63)
GREEN = (80, 190, 110)
BUTTON = (61, 53, 97)
BUTTON_HOVER = (107, 92, 165)

def DrawText(Screen, Text, Font, Colour, X, Y, Centre=False):
    Image = Font.render(Text, True, Colour)
    if Centre:
        Position = Image.get_rect(center=(X, Y))
    else:
        Position = Image.get_rect(topleft=(X, Y))
    Screen.blit(Image, Position)

class Button:
    def __init__(self, Text, X, Y, Width, Height):
        self.__Text = Text
        self.__Rect = pygame.Rect(X, Y, Width, Height)

    def GetRect(self):
        return self.__Rect

    def IsHovered(self):
        return self.__Rect.collidepoint(pygame.mouse.get_pos())

    def IsClicked(self, Event):
        return (Event.type == pygame.MOUSEBUTTONDOWN 
                and Event.button == 1 
                and self.__Rect.collidepoint(Event.pos))

    def Draw(self, Screen, Font):
        Colour = BUTTON
        if self.IsHovered():
            Colour = BUTTON_HOVER
        pygame.draw.rect(Screen, Colour, self.__Rect, border_radius=8)
        pygame.draw.rect(Screen, GOLD, self.__Rect, 2, border_radius=8)
        DrawText(Screen, self.__Text, Font, WHITE,
                 self.__Rect.centerx, self.__Rect.centery, True)

class HealthBar:
    def __init__(self, X, Y, Width, Height, Colour):
        self.__Rect = pygame.Rect(X, Y, Width, Height)
        self.__Colour = Colour
    def Draw(self, Screen, Current, Maximum):
        pygame.draw.rect(Screen, DARK_GREY, self.__Rect, border_radius=4)
        FillWidth = int(self.__Rect.width * Current / Maximum)
        Fill = pygame.Rect(self.__Rect.x, self.__Rect.y,
                           FillWidth, self.__Rect.height)
        pygame.draw.rect(Screen, self.__Colour, Fill, border_radius=4)
        pygame.draw.rect(Screen, WHITE, self.__Rect, 2, border_radius=4)

class ItemButton(Button):
    def __init__(self, ThisItem, Index, X, Y, Width, Height):
        super().__init__(ThisItem.Describe(), X, Y, Width, Height)
        self.__Item = ThisItem
        self.__Index = Index

    def GetIndex(self):
        return self.__Index 

    def Draw(self, Screen, Font):
        super().Draw(Screen, Font)
        Rect = self.GetRect()
        Square = pygame.Rect(
            Rect.x + 14, Rect.centery - 9, 18, 18
        )
        pygame.draw.rect(Screen, self.__Item.GetColour(), Square)

PALETTE = {
    "k": (30, 28, 40),      # black
    "w": (235, 232, 220),   # white / bone
    "h": (170, 172, 190),   # steel
    "s": (240, 200, 160),   # skin
    "b": (70, 110, 200),    # blue
    "r": (200, 60, 60),     # red
    "y": (240, 200, 80),    # gold
    "n": (120, 80, 50),     # brown
    "g": (110, 180, 80),    # green
    "o": (140, 150, 80),    
    "a": (150, 145, 155),   
    "p": (230, 150, 170),   
}

SPRITE_PATTERNS = {
    "Hero": [
        "...hhhh.....",
        "..hhhhhh...w",
        "..hkhhkh..w.",
        "..hssssh.w..",
        "...ssss.w...",
        "..bbbbbbn...",
        ".sbbybbbs...",
        ".sbbbbbb....",
        "..bbbbbb....",
        "..nn..nn....",
        "..kk..kk....",
        ".kkk..kkk...",
    ],
    "Rat": [
        "............",
        "............",
        "............",
        "..pp........",
        ".paaa.......",
        "aaakaaaa....",
        "aaaaaaaaa...",
        ".aaaaaaaaap.",
        "..aaaaaaa..p",
        "..a.a..a.a.p",
        "...........p",
        "............",
    ],
    "Goblin": [
        "............",
        "...gggggg...",
        "gggggggggggg",
        ".ggrggggrgg.",
        "..gggggggg..",
        "...gkkkkg...",
        "....gggg....",
        "..gnnnnnng..",
        ".gg.nnnn.gg.",
        "....nnnn....",
        "....g..g....",
        "...gg..gg...",
    ],
    "Skeleton": [
        "....wwww....",
        "...wwwwww...",
        "...wkwwkw...",
        "...wwwwww...",
        "....wkkw....",
        ".....ww.....",
        "...wwwwww...",
        "..w.wwww.w..",
        "..w.wwww.w..",
        ".....ww.....",
        "....w..w....",
        "...ww..ww...",
    ],
    "Ogre King": [
        "...y.yy.y...",
        "...yyyyyy...",
        "..oooooooo..",
        ".oorooooroo.",
        ".oooooooooo.",
        ".oowkkkkwoo.",
        "..oooooooo..",
        "oooonnnnoooo",
        "oo.nnnnnn.oo",
        "oo.nnnnnn.oo",
        "...oo..oo...",
        "..ooo..ooo..",
    ],
    "Slime": [
    "...gggggg...",
    "..gggggggg..",
    ".gggggggggg.",
    "gggggggggggg",
    "gggggggggggg",
    "ggggkgggkggg",
    "gggggggggggg",
    ".gggggggggg.",
    "..gggggggg..",
    "...gggggg...",
    "...gg..gg...",
    "..gg....gg..",
],

"Skeleton Brute": [
    "...wwwwww...",
    "..wwwwwwww..",
    ".wwwwwwwwww.",
    ".wwkwwwwkww.",
    ".wwwwrrwwww.",
    "..wwwwwwww..",
    "...wwwwww...",
    "..nnnnnnnn..",
    "..nnwwwwnn..",
    "...nnnnnn...",
    "...nn..nn...",
    "..nnn..nnn..",
],

"Wyvern": [
    "...rrrrrr...",
    "..rrrrrrrr..",
    ".rrryrrrrrr.",
    "rrr.rrrr.rrr",
    "rrrrrrrrrrrr",
    ".rrrkkkkrrr.",
    "..rrrrrrrr..",
    "...rrrrrr...",
    "..rrr..rrr..",
    ".rrr....rrr.",
    "rrr......rrr",
    "rr.........r",
],

"Minotaur": [
    "w..........w",
    "ww..nnnn..ww",
    "wwnnnnnnnnww",
    ".nnnrnnrnnn.",
    ".nnnnnnnnnn.",
    "..nnkkkkkn..",
    ".nnnnnnnnnn.",
    "nnnn.nn.nnnn",
    "nnn..nn..nnn",
    "...nnnnnn...",
    "...nn..nn...",
    "..nnn..nnn..",
    ],

"FireElemental": [
    ".....yy.....",
    "....yyyy....",
    "..r.yyyy.r..",
    ".rrryyyyrrr.",
    "rrrkyyyykrrr",
    "rrrryyyyrrrr",
    ".rrrrkkrrrr.",
    "..rrrrrrrr..",
    "...rrrrrr...",
    "....rrrr....",
    ".....rr.....",
    "....r..r....",
    ],

"VampireBat": [
    "............",
    "............",
    "....k..k....",
    "k...kkkk...k",
    "kk.kkrkkr.kk",
    "kkkkkkkkkkkk",
    "kkkkkkkkkkkk",
    ".kk.kwkw.kk.",
    "....kkkk....",
    "....k..k....",
    "............",
    "............",
    ],
    "DragonKing": [
        "w..y..yyyy..y..w",
        "ww.yyyyyyyyyy.ww",
        ".wwrrrrrrrrrrww.",
        "..rrrrrrrrrrrr..",
        "..rrryyrrryyrr..",
        "..rrkkyrrkkyrr..",
        ".rrrrrrrrrrrrrr.",
        "rrrrrrrrrrrrrrrr",
        "r.w.w.w.w.w.w.rr",
        "r.kkkkkkkkkkkk.r",
        "..rr.yyyyyy.rr..",
        ".rrr.yyyyyy.rrr.",
        "rrr..yyyyyy..rrr",
        "rr...yyyyyy...rr",
        ".....rr..rr.....",
        "....rrr..rrr....",
    ],

    "LichKing": [
        ".....y.yy.y.....",
        ".....yyyyyy.....",
        "....wwwwwwww....",
        "...wwwwwwwwww...",
        "...wwrkwwkrww...",
        "....wwwwwwww....",
        ".r...wwkkww.....",
        "ryr.kkkkkkkk....",
        ".n.kkkkkkkkkk...",
        ".nkkkkkkkkkkkk..",
        ".nkk.kkkkkk.kk..",
        ".n...kkkkkk.....",
        ".n..kkkkkkkk....",
        ".n..kkkkkkkk....",
        ".n.kkkkkkkkkk...",
        ".n.kkkkkkkkkk...",
    ],
}

def MakeSprite(Pattern, Scale):
    Width = len(Pattern[0]) * Scale
    Height = len(Pattern) * Scale
    Image = pygame.Surface((Width, Height), pygame.SRCALPHA)
    for Row in range(len(Pattern)):
        for Col in range(len(Pattern[Row])):
            Colour = PALETTE.get(Pattern[Row][Col])
            if Colour is not None:
                X = Col * Scale
                Y = Row * Scale
                pygame.draw.rect(Image, Colour, (X, Y, Scale, Scale))
    return Image

def MakeAllSprites():
    Sprites = {}
    for Name in SPRITE_PATTERNS:
        Scale = 10
        if Name == "Orge King" or Name == "Dragon":
            Scale = 15
        Sprites[Name] = MakeSprite(SPRITE_PATTERNS[Name], Scale)
    return Sprites

