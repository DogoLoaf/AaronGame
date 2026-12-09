from rpg_model import Log, Item, Weapon, Potion, Player

Hero = Player("Alex")
Hero.AddItem(Weapon("Iron Sword", 20, 3))
Hero.AddItem(Potion("Small Potion", 5, 10))
Hero.UseItem(0)
print(Hero.GetWeaponName(), Hero.GetEXP(),
      Hero.GetEXPToNext())
for ThisItem in Hero.GetInventory():
    print(ThisItem.GetName(), ThisItem.GetColour())
for Message in Log.GetRecent(3):
    print(">", Message)
