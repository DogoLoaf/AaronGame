DND Game
VIDEO DEMO:
DESCRIPTION:
A game inspired by dungeons and dragons where the hero goes through each floor defeating enemies 
but beware of powerful enemies and bosses which can overpower the hero. 
I created different classes for examples the hero, enemy classes with its parent class being character inheriting all the general attributes such as name, health, MaxHealth, Strength etc.
An adventure game can't not include items. Since the game I'm making isn't a regular DND adventure, I've added in some items from different backgrounds to make it more interesting with the base classes being weapons and potions (consumables which give the character more HP)
Bosses are a subclass of enemy which have different stats and dialogues with the addition of dropping boss specific weapons.
One of the drawbacks of my game is that you can't get rid of weapons or items you don't want in your inventory and you can get multiple of the same weapons which makes it repetitive. 
Then I made a separate file called rpg_game which dictates how the game runs with the different states that the game could be in (Title Screen, Battle, Inventory, GameOver) 
Because I didn't want this to be a 2D command line style game I received help in implementing this with the help of pygame which was programmed in the rpg_ui file.
I started off easy, first learning how to make the title screen which was a checkered style pattern with my title and input bar for the hero's name to be inputted with the rect fucntion. 
Secondly, I made the pixel art for the hero and some enemy characters then asked some friends for some inspiration for additional bosses and enemies. 
I drew them with individual letters (e,g ...rrrr... so theres 4 empty pixels before having red coloured pixels, r is a variable which stores the colour (###, ###, ###))

There are also different test files for the 3 mains files to make sure that all the functions are working properly 
            
