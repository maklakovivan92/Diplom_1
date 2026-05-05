from ingredient import Ingredient

class TestIngredient:

    def test_ingredient_init(self):
        ingredient = Ingredient("SAUCE", "ketchup", 50)

        assert ingredient.type == "SAUCE"
        assert ingredient.name == "ketchup"
        assert ingredient.price == 50


    def test_ingredient_get_type(self):
        ingredient = Ingredient("SAUCE", "ketchup", 50)

        assert ingredient.get_type() == "SAUCE"


    def test_ingredient_get_name(self):
        ingredient = Ingredient("SAUCE", "ketchup", 50)

        assert ingredient.get_name() == "ketchup"


    def test_ingredient_get_price(self):
        ingredient = Ingredient("SAUCE", "ketchup", 50)

        assert ingredient.get_price() == 50
    