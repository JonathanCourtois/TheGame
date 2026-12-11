import random
from .entity import Entity
from src.utils.random_generator import Rarity, roll_d, roll_n_d

# TheGame/src/Object/test_Entitys.py

def test_entity_initialization():
    entity = Entity()
    assert entity.name          == "Entity"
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

def test_get_equipment_name():
    entity = Entity()
    assert entity.get_equipment_name(random.randint(1, 100)) == "E Error"

def test_get_inventory_item_name():
    entity = Entity()
    assert entity.get_inventory_item_name(random.randint(1, 100)) == "E Error"

def test_calculate_cr():
    entity      = Entity()
    expected_cr = int((entity.constitution + entity.strength + entity.focus + entity.level + entity.speed + entity.maxlife/10) / 6)
    assert entity.calculate_cr() == expected_cr

def test_roll_d():
    for _ in range(100):
        result = roll_d(6)
        assert 1 <= result <= 6

def test_roll_n_d():
    for _ in range(100):
        result = roll_n_d(3, 6)
        assert 3 <= result <= 18

def test_attack():
    entity = Entity()
    hit, damage, combat_log = entity.attack()
    assert 1 <= hit <= entity.speed
    assert 1 <= damage <= entity.strength * 2  # critical hit doubles the dice
    assert isinstance(combat_log, str)

def test_defend():
    entity       = Entity()
    initial_life = entity.life
    entity.defend(hit=5, damage=3)
    assert entity.life <= initial_life

def test_heal():
    entity         = Entity()
    entity.maxlife = 10
    entity.life    = 5
    entity.heal(10)
    assert entity.life == entity.maxlife

def test_rename():
    entity = Entity()
    entity.rename("NewName")
    assert entity.name == "NewName"

def test_check_level():
    entity    = Entity()
    entity.xp = (4 * entity.level) ** 2
    entity.Check_level(randomize=True)  # randomize=True to avoid the interactive prompt
    assert entity.level == 2

def test_gain_xp():
    entity = Entity()
    entity.gain_xp((4 * entity.level) ** 2, randomize=True)
    assert entity.level == 2

def test_upgrade_stats():
    entity = Entity()
    def total(e):
        return e.constitution + e.strength + e.focus + e.speed + e.maxlife
    before = total(entity)
    entity.upgrade_stats(credit=2, randomize=True)
    assert total(entity) > before

def test_generate():
    for i in range(10):
        rentity = Entity().generate()
        assert rentity.rarity.name in ["S", "A", "B", "C", "D"]
        assert 1 <= rentity.level <= rentity.maxlevel
        assert 1 <= rentity.constitution <= 50
        assert 1 <= rentity.strength <= 50
        assert 1 <= rentity.focus <= 50
        assert 1 <= rentity.speed <= 50
        assert 10 <= rentity.life <= 500
        assert 10 <= rentity.maxlife <= 500
        rentity = Entity().generate(level=5)
        assert rentity.level == 5
        assert rentity.rarity.name in ["S", "A", "B", "C", "D"]
        rentity = Entity().generate(rarity=Rarity.A)
        assert rentity.rarity.name == "A"
        assert 1 <= rentity.level <= rentity.maxlevel
        rentity = Entity().generate(level=3, rarity=Rarity.B)
        assert rentity.level == 3
        assert rentity.rarity.name == "B"
