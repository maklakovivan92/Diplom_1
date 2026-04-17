from ingredient import Ingredient

def test_ingredient_init():
    ingredient = Ingredient("SAUCE", "ketchup", 50)

    assert ingredient.type == "SAUCE"
    assert ingredient.name == "ketchup"
    assert ingredient.price == 50


def test_ingredient_get_type():
    ingredient = Ingredient("SAUCE", "ketchup", 50)

    assert ingredient.get_type() == "SAUCE"


def test_ingredient_get_name():
    ingredient = Ingredient("SAUCE", "ketchup", 50)

    assert ingredient.get_name() == "ketchup"


def test_ingredient_get_price():
    ingredient = Ingredient("SAUCE", "ketchup", 50)

    assert ingredient.get_price() == 50
    