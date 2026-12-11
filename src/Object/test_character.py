import pytest
from .character import Character
from src.utils.random_generator import Rarity
from src.utils.console import render_to_text

# TheGame/src/Entity/test_character.py

def test_character_initialization():
    entity = Character()
    assert entity.name          == "Character"
    assert entity.rarity.name   == "D"
    assert entity.constitution  == 1
    assert entity.strength      == 1
    assert entity.focus         == 1
    assert entity.speed         == 1
    assert entity.life          == 10
    assert entity.maxlife       == 10
    assert entity.level         == 1
    assert entity.maxlevel      == 25
    assert entity.cr            == entity.calculate_cr()
    assert entity.gold          == 0
    assert entity.xp            == 0
    assert entity.inventory     == []
    for key in entity.equipment.keys():
        assert entity.equipment[key] == None

def test_generate():
    for i in range(10):
        rentity = Character().generate()
        assert rentity.rarity.name in ["S", "A", "B", "C", "D"]
        assert rentity.level == 1
        assert 1 <= rentity.constitution <= 50
        assert 1 <= rentity.strength <= 50
        assert 1 <= rentity.focus <= 50
        assert 1 <= rentity.speed <= 50
        assert 10 <= rentity.life <= 500
        assert 10 <= rentity.maxlife <= 500
        rentity = Character().generate(level=5)
        assert rentity.level == 5
        assert rentity.rarity.name in ["S", "A", "B", "C", "D"]
        rentity = Character().generate(rarity=Rarity.A)
        assert rentity.rarity.name == "A"
        assert 1 <= rentity.level <= rentity.maxlevel
        rentity = Character().generate(level=3, rarity=Rarity.B)
        assert rentity.level == 3
        assert rentity.rarity.name == "B"

def test_display_sheet():
    entity = Character().generate(level=1, rarity=Rarity.D)
    sheet = render_to_text(entity.display_sheet())
    for expected in ["Character", "Class D", "Level", "CR", "Life", "Constitution", "Speed",
                     "Strength", "Focus", "Gold", "XP", "Inventory", "Equipment",
                     "head", "body", "legs", "feet", "neck", "ring1", "ring2", "belt",
                     "left hand", "right hand", "Empty",
                     str(entity.life), str(entity.level), str((4*entity.level)**2)]:
        assert expected in sheet, f"{expected!r} not found in sheet"

def test_displayed_name():
    entity = Character().generate(level=1, rarity=Rarity.D)
    displayed_name = entity.displayed_name()
    assert displayed_name == "[rarity.D]Character[/]"

    entity.name = "Hero"
    displayed_name = entity.displayed_name()
    assert displayed_name == "[rarity.D]Hero[/]"

def test_life_status():
    entity = Character().generate(level=1, rarity=Rarity.D)
    assert "looks to handle it" in entity.life_status()

    entity.life = entity.maxlife*0.49
    assert "looks wounded" in entity.life_status()

    entity.life = entity.maxlife*0.19
    assert "looks really bad" in entity.life_status()


        