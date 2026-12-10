import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame
import pytest
from unittest.mock import patch

from rpg_model import (
    MessageLog,
    Item,
    Weapon,
    Potion,
    Scroll,
    Character,
    Player,
    Enemy,
    Boss,
    Log,
)
from rpg_ui import (
    DrawText,
    Button,
    HealthBar,
    ItemButton,
    MakeSprite,
    MakeAllSprites,
    SPRITE_PATTERNS,
    WHITE,
    GREEN,
)


@pytest.fixture(autouse=True)
def reset_log():
    Log.Clear()
    yield
    Log.Clear()


@pytest.fixture(scope="module")
def pygame_init():
    pygame.init()
    yield
    pygame.quit()


def test_message_log_add_and_get_recent():
    msg_log = MessageLog(3)
    for letter in "ABCDE":
        msg_log.Add(letter)

    assert msg_log.GetRecent(2) == ["D", "E"]
    assert msg_log.GetRecent(5) == ["C", "D", "E"]


def test_message_log_clear():
    msg_log = MessageLog(5)
    msg_log.Add("Hello")
    msg_log.Clear()
    assert msg_log.GetRecent(5) == []




def test_item_properties_and_use():
    rock = Item("Pebble", 10)
    assert rock.GetName() == "Pebble"
    assert rock.GetValue() == 10
    assert rock.Describe() == "Pebble is worth 10 gold"
    assert rock.GetColour() == (160, 160, 170)

    rock.SetValue(25)
    assert rock.GetValue() == 25
    rock.SetValue(-5)  # Negative values should be ignored
    assert rock.GetValue() == 25

    hero = Player("Alex")
    assert rock.Use(hero) is False
    assert "Pebble can't be used." in Log.GetRecent(1)


def test_weapon_equip_and_damage():
    sword = Weapon("Iron Sword", 20, 4)
    hero = Player("Alex")

    assert sword.GetDamage() == 4
    assert sword.Describe() == "(Iron Sword does 4 damage)"
    assert sword.GetColour() == (220, 90, 80)


    assert sword.Use(hero) is False
    assert hero.GetWeaponName() == "Iron Sword"


def test_potion_heals_and_is_consumed():
    potion = Potion("Small Potion", 5, 10)
    hero = Player("Alex")
    hero.TakeDamage(15)
    assert hero.GetHP() == 15

    assert potion.Describe() == "(Small Potion heals 10 HP)"
    assert potion.GetColour() == (70, 190, 170)
    assert potion.Use(hero) is True
    assert hero.GetHP() == 25


def test_scroll_describe():
    scroll = Scroll("Fire Scroll", 15, "Fireball")
    assert scroll.Describe() == "(Fire Scroll casts Fireball)"

test_scroll_describe()
def test_character_health_bounds_and_alive():
    char = Character("Dummy", 20, 5)
    assert char.IsAlive() is True
    assert char.GetHP() == 20
    assert char.GetMaxHP() == 20

    char.TakeDamage(8)
    assert char.GetHP() == 12

    char.Heal(50)
    assert char.GetHP() == 20

    char.TakeDamage(100)
    assert char.GetHP() == 0
    assert char.IsAlive() is False


def test_character_increase_max_hp_and_strength():
    char = Character("Fighter", 30, 5)
    char.IncreaseMaxHP(10)
    assert char.GetMaxHP() == 40
    assert char.GetHP() == 40

    char.SetStrength(3)
    assert char.GetStrength() == 8


def test_player_damage_calculation_with_and_without_weapon():
    hero = Player("Alex")
    with patch("rpg_model.random.randint", return_value=3):
        assert hero.CalculateDamage() == 3

        hero.Equip(Weapon("Iron Sword", 20, 4))
        assert hero.CalculateDamage() == 7


def test_player_gold_and_exp_level_up():
    hero = Player("Alex")
    assert hero.GetLevel() == 1
    assert hero.GetEXP() == 0
    assert hero.GetEXPToNext() == 30
    assert hero.GetGold() == 0

    hero.AddGold(15)
    assert hero.GetGold() == 15

    hero.GainEXP(35)
    assert hero.GetLevel() == 2
    assert hero.GetEXP() == 5
    assert hero.GetEXPToNext() == 130
    assert hero.GetStrength() > 5
    assert hero.GetMaxHP() > 30


def test_player_inventory_copy_and_use_item():
    hero = Player("Alex")
    bag = hero.GetInventory()
    bag.append(Potion("Fake", 1, 1))
    assert len(hero.GetInventory()) == 0
    assert hero.UseItem(-1) is False
    assert hero.UseItem(0) is False
    assert "Invalid Choice" in Log.GetRecent(1)


def test_enemy_and_boss_attributes_and_attack():
    loot = Weapon("Bone", 1, 3)
    enemy = Enemy("Skeleton Brute", 50, 7, 15, 9, loot)
    assert enemy.GetEXPReward() == 15
    assert enemy.GetGoldReward() == 9
    assert enemy.GetLoot() is loot
    assert enemy.GetMaxHP() == 50

    hero = Player("Alex")
    boss = Boss("DragonKing", 65, 3, 90, 30, None)
    with patch("rpg_model.random.randint", side_effect=[1, 3]):
        boss.Attack(hero)

    assert hero.GetHP() == 24
    assert "DragonKing SLAMS you for 6!" in Log.GetRecent(1)



def test_button_click_detection(pygame_init):
    btn = Button("Attack", 100, 100, 200, 50)
    inside_event = pygame.event.Event(
        pygame.MOUSEBUTTONDOWN, {"button": 1, "pos": (150, 125)}
    )
    outside_event = pygame.event.Event(
        pygame.MOUSEBUTTONDOWN, {"button": 1, "pos": (50, 50)}
    )
    right_click_event = pygame.event.Event(
        pygame.MOUSEBUTTONDOWN, {"button": 3, "pos": (150, 125)}
    )

    assert btn.IsClicked(inside_event) is True
    assert btn.IsClicked(outside_event) is False
    assert btn.IsClicked(right_click_event) is False


def test_make_sprite_and_make_all_sprites(pygame_init):
    sprites = MakeAllSprites()
    assert set(sprites.keys()) == set(SPRITE_PATTERNS.keys())
    for name, surface in sprites.items():
        assert isinstance(surface, pygame.Surface)
        assert surface.get_width() > 0
        assert surface.get_height() > 0


def test_draw_helpers_render_without_error(pygame_init):
    surface = pygame.Surface((400, 300))
    font = pygame.font.Font(None, 24)
    hp_bar = HealthBar(10, 10, 100, 20, GREEN)
    potion = Potion("Small Potion", 5, 10)
    item_btn = ItemButton(potion, 0, 10, 50, 200, 40)
    DrawText(surface, "Test", font, WHITE, 50, 50, Centre=True)
    hp_bar.Draw(surface, 15, 30)
    item_btn.Draw(surface, font)
