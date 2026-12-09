import random

class MessageLog:
    def __init__(self, MaxMessages):
        self.__Messages = []
        self.__MaxMessages = MaxMessages

    def Add(self, Text):
        self.__Messages.append(Text)
        if len(self.__Messages) > self.__MaxMessages:
            self.__Messages.pop(0)

    def GetRecent(self, Count):
        return self.__Messages[-Count:]

    def Clear(self):
        self.__Messages = []

Log = MessageLog(50)


class Item:
    def __init__(self, Name, Value):
        self.__Name = Name 
        self.__Value = Value

    def GetColour(self):
        return (160, 160, 170)
    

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
        Log.Add(f"{self.__Name} can't be used.")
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
    def GetColour(self):
        return (220, 90, 80)
    
class Potion(Item):
    def __init__(self, Name, Value, HealAmount):
        super().__init__(Name, Value)
        self.__HealAmount = HealAmount
    def Describe(self):
        return f"({self.GetName()} heals {self.__HealAmount} HP)"
    def Use(self,User):
        User.Heal(self.__HealAmount)
        Log.Add(f"{User.GetName()} heals {self.__HealAmount} HP.")
        return True
    def GetColour(self):
        return (70, 190, 170)
    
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

    def IncreaseMaxHP(self, Amount):
        self.__MaxHP += Amount
        self.__HP += Amount
        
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

    def GetMaxHP(self):
        return self.__MaxHP

    def TakeDamage(self, Amount):
        self.SetMaxHP(self.__HP - Amount)

    def Heal(self, Amount):
        self.SetMaxHP(self.__HP + Amount)
    
    

class Player(Character):
    def __init__(self, Name):
        super().__init__(Name, 30, 5)
        self.__Level = 1
        self.__EXP = 0
        self.__EXPToNext = 30
        self.__Gold = 0
        self.__Inventory = []
        self.__Weapon = None
    def GetEXP(self):
        return self.__EXP

    def GetGold(self):
        return self.__Gold


    def GetEXPToNext(self):
        return self.__EXPToNext

    def GetWeaponName(self):
        
        return self.__Weapon.GetName() if self.__Weapon else None

    def GetInventory(self):
        return self.__Inventory.copy()


    def GetLevel(self):
        return self.__Level
    
    def AddGold(self, Amount):
        self.__Gold += Amount
    
    def AddItem(self, NewItem):
        for Item in Inventory:
            if Item.GetName() == NewItem.GetName():
                Log.Add(f"{You already own this item}")
            else:
                self.__Inventory.append(NewItem)
                Log.Add(f"{NewItem.GetName()} has been collected")
    
    def ShowInventory(self):
        if len(self.__Inventory) == 0:
            Log.Add("Inventory is empty")
            return False
        for Index in range(len(self.__Inventory)):
            ThisItem = self.__Inventory[Index]
            Log.Add(f" {Index + 1}- {ThisItem.Describe()}")
        return True
    
    def GainEXP(self, Amount):
        self.__EXP += Amount
        Log.Add(f"{self.GetName()} gains {Amount} EXP")
        Log.Add(f"{self.GetName()} has {self.__EXP} / {self.__EXPToNext} EXP")
        while self.__EXP >= self.__EXPToNext:
            self.__EXP -= self.__EXPToNext
            self.LevelUp()

    def LevelUp(self):
        self.__Level += 1
        self.__EXPToNext += 100
        self.IncreaseMaxHP(self.GetHP() + 5)
        self.SetStrength(self.GetStrength() + 2)
        self.Heal(self.GetHP())
        Log.Add(f"*** LEVEL UP! New Level {self.__Level} ***")
    
    def Equip(self, NewWeapon):
        self.__Weapon = NewWeapon
        Log.Add(f"{self.GetName()} equips {NewWeapon.GetName()}.")
    
    def UseItem(self, Index):
        if Index < 0 or Index >= len(self.__Inventory):
            Log.Add("Invalid Choice")
            return False
        ChosenItem = self.__Inventory[Index]
        UsedUp = ChosenItem.Use(self)
        if UsedUp:
            self.__Inventory.pop(Index)
        return True
    
    def CalculateDamage(self):
        Damage = super().CalculateDamage()
        if self.__Weapon is not None:
            Damage += self.__Weapon.GetDamage()
        return Damage
    
class Enemy(Character):
    def __init__(self, Name, MaxHP, Strength, EXPReward, GoldReward, Loot):
        super().__init__(Name, MaxHP, Strength)
        self.__EXPReward = EXPReward
        self.__GoldReward = GoldReward
        self.__Loot = Loot
        self.__MaxHP = MaxHP
    
    def GetEXPReward(self):
        return self.__EXPReward
    
    def GetGoldReward(self):
        return self.__GoldReward
    
    def GetLoot(self):
        return self.__Loot
    
    def GetMaxHP(self):
        return self.__MaxHP
    
    def LevelUp(self):
        self.IncreaseMaxHP(self.GetHP() + 5)
        self.SetStrength(self.GetStrength() + 2)
        Log.Add(f"*** Enemy's are going tougher ***")

class Boss(Enemy):
    def Attack(self, Target):
        if random.randint(1, self.CalculateDamage()) == 1:
            Damage = self.CalculateDamage() * 2
            Target.TakeDamage(Damage)
            Log.Add(f"{self.GetName()} SLAMS you for {Damage}!")
        else:
            super().Attack(Target)


    
