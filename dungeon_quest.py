import random

class Item:
    def __init__(self, Name, Value):
        self.__Name = Name 
        self.__Value = Value

    def GetName(self):
        return self.__Name
    
    def GetValue(self):
        return self.__Value
    
    def Describe(self):
        return f"{self.__Name} is worth {self.__Value} gold"
    
    def SetValue(self, NewValue):
        if NewValue >= 0:
            self.__Value = NewValue

    
    def Use(self, User):
        print(f"{self.__Name} can't be used.")
        return False
    
    
class Weapon(Item):
    def __init__(self, Name, Value, Damage):
        super().__init__(Name, Value)
        self.__Damage = Damage
    def GetDamage(self):
        return self.__Damage
    def Describe(self):
        return f"({self.GetName()} does {self.__Damage} damage)"
    def Use(self, User):
        User.Equip(self)
        return False
class Potion(Item):
    def __init__(self, Name, Value, HealAmount):
        super().__init__(Name, Value)
        self.__HealAmount = HealAmount
    def Describe(self):
        return f"({self.GetName()} heals {self.__HealAmount} HP)"
    def Use(self,User):
        User.Heal(self.__HealAmount)
        print(f"{User.GetName()} heals {self.__HealAmount} HP.")
        return True
    
class Scroll(Item):
    def __init__(self, Name, Value, Use):
        super().__init__(Name, Value)
        self.__Use = Use
    def Describe(self):
        return f"({self.GetName()} casts {self.__Use})"

class Character:
    def __init__(self, Name, MaxHP, Strength):
        self.__Name = Name
        self.__MaxHP = MaxHP
        self.__HP = MaxHP
        self.__Strength = Strength
    
    def SetMaxHP(self, NewHP):
        if NewHP < 0:
            NewHP = 0
        elif NewHP > self.__MaxHP:
            NewHP = self.__MaxHP
        self.__HP = NewHP
    def CalculateDamage(self):
        return random.randint(1, self.__Strength)
    
    def SetStrength(self, Amount):
        self.__Strength += Amount
    
    def Attack(self, Target):
        Damage = self.CalculateDamage()
        Target.TakeDamage(Damage)
        print (f"{self.__Name} hit {Target.GetName()} for {Damage}!")

    def IsAlive(self):
        return self.__HP > 0
    
    def GetStrength(self):
        return self.__Strength 

    def GetHP(self):
        return self.__HP
    def GetName(self):
        return self.__Name

    def TakeDamage(self, Amount):
        self.SetMaxHP(self.__HP - Amount)

    def Heal(self, Amount):
        self.SetMaxHP(self.__HP + Amount)
    
    def ShowStatus(self):
        print(f"{self.__Name} has {self.__HP}/{self.__MaxHP} HP")

class Player(Character):
    def __init__(self, Name):
        super().__init__(Name, 30, 5)
        self.__Level = 1
        self.__EXP = 0
        self.__EXPToNext = 30
        self.__Gold = 0
        self.__Inventory = []
        self.__Weapon = None
    
    def GetLevel(self):
        return self.__Level
    
    def AddGold(self, Amount):
        self.__Gold += Amount
    
    def AddItem(self, NewItem):
        self.__Inventory.append(NewItem)
        print(f"{NewItem} has been collected")
    
    def ShowInventory(self):
        if len(self.__Inventory) == 0:
            print("Inventory is empty")
            return False
        for Index in range(len(self.__Inventory)):
            ThisItem = self.__Inventory[Index]
            print(f" {Index + 1}- {ThisItem.Describe()}")
        return True
    
    def GainEXP(self, Amount):
        self.__EXP += Amount
        print (f"{self.GetName()} gains {Amount} EXP")
        print (f"{self.GetName()} has {self.__EXP} / {self.__EXPToNext} EXP")
        while self.__EXP >= self.__EXPToNext:
            self.__EXP -= self.__EXPToNext
            self.LevelUp()

    def LevelUp(self):
        self.__Level += 1
        self.__EXPToNext += 20
        self.SetMaxHP(self.GetHP() + 5)
        self.SetStrength(self.GetStrength() + 2)
        self.Heal(self.GetHP())
        print (f"*** LEVEL UP! New Level {self.__Level} ***")
    
    def Equip(self, NewWeapon):
        self.__Weapon = NewWeapon
        print(f"{self.GetName} equips {NewWeapon.GetName()}.")
    
    def UseItem(self, Index):
        if Index < 0 or Index >= len(self.__Inventory):
            print("Invalid Choice")
            return False
        ChosenItem = self.__Inventory(Index)
        UsedUp = ChosenItem.Use(self)
        if UsedUp:
            self.__Inventory.pop(Item)
        return True
    
    def CalculateDamage(self):
        Damage = self.CalculateDamage()
        if self.__Weapon is not None:
            Damage += self.__Weapon.GetDamage()
        return Damage
    
class Enemy(Character):
    def __init__(self, Name, MaxHP, Strength, EXPReward, GoldReward, Loot):
        super().__init__(Name, MaxHP, Strength)
        self.__EXPReward = EXPReward
        self.__GoldReward = GoldReward
        self.__Loot = Loot
    
    def GetEXPReward(self):
        return self.__EXPReward
    
    def GetGoldReward(self):
        return self.__GoldReward
    def GetLoot(self):
        return self.__Loot

class Boss(Enemy):
    def Attack(self, Target):
        if random.randint(1, self.__Strength) == 1:
            Damage = self.CalculateDamage() * 2
            Target.TakeDamage(Damage)
            print(f"{self.GetName} SLAMS you for {Damage}!")
        else:
            super().Attack(Target)


class Game:
    def __init__(self):
        self.__Player = None
        self.__Floor = 1
    def CreateLoot(self):
        Options = [Potion("Small Potion", 5, 10),
                   Weapon("Knife", 15, 3),
                   None]
        return random.choice(Options)

    def CreateEnemy(self):
        Floor = self.__Floor
        if Floor % 5 == 0:
            return Boss("Ogre king", 30 + Floor * 3, 5 + Floor // 2,
                        60, 50, Weapon("Ogre Club", 60, 8))
        Templates = [("Rat", 8, 3, 6, 2),
                     ("Goblin", 14, 4, 10, 5),
                     ("Skeleton", 18, 5, 14, 8)]
        Name, HP, Strength, EXP, Gold = random.choice(Templates)
        Bonus = Floor - 1
        return Enemy(Name , HP + Bonus, Strength + Bonus // 2,
                     EXP + Bonus * 2, Gold + Bonus, self.CreateLoot())
    def Battle(self, Foe):
        print(f"\n === Floor {self.__Floor}: {Foe.GetName()}!")
        self.__Player.GainEXP(Foe.GetEXPReward())
        self.__Player.AddGold(Foe.GetGoldReward())
        if Foe.GetLoot() is not None:
            self.__Player.AddItem(Foe.GetLoot())

    def PlayerTurn(self, Foe):
        while True:
            Choice = input("\n1) Attack  2) Use Item  3) Run >")
            if Choice == "1":
                self.__Player.Attack(Foe)
                return "fight"
            elif Choice == "2":
                if self.__Player.ShowInventory():
                    Pick = input("Item number: ")
                    if Pick.isdigit():
                        if self.__Player.UseItem(int(Pick) - 1):
                            return "fight"
                    else:
                        print("Invalid Choice.")


