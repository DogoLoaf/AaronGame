from rpg_model import Player, Weapon, Potion 

Hero = Player("Alex")
Hero.AddItem(Weapon("Iron Sword", 20, 3))
Hero.AddItem(Potion("Small Pot", 5, 10))
Bag = Hero.GetInventory()
Bag.clear()
print(len(Bag))
print(len(Hero.GetInventory()))