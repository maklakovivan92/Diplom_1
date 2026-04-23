from burger import Burger
from bun import Bun
from ingredient import Ingredient
from unittest.mock import Mock
import pytest


class TestBurger:

    def test_burger_init(self):
        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []


    def test_set_buns(self):
        burger = Burger()
        bun = Bun("white bun", 200)

        burger.set_buns(bun)

        assert burger.bun == bun


    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient("SAUCE", "ketchup", 50)

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]


    def test_remove_ingredient(self):
        burger = Burger()

        i1 = Ingredient("SAUCE", "ketchup", 50)
        i2 = Ingredient("FILLING", "cutlet", 100)

        burger.add_ingredient(i1)
        burger.add_ingredient(i2)

        burger.remove_ingredient(0)

        assert burger.ingredients == [i2]


    def test_move_ingredient(self):
        burger = Burger()

        i1 = Ingredient("SAUCE", "ketchup", 50)
        i2 = Ingredient("SAUCE", "mayo", 60)
        i3 = Ingredient("FILLING", "cutlet", 100)

        burger.add_ingredient(i1)
        burger.add_ingredient(i2)
        burger.add_ingredient(i3)

        burger.move_ingredient(2, 0)

        assert burger.ingredients == [i3, i1, i2]


    def test_get_price(self):
        burger = Burger()

        bun = Bun("white bun", 100)
        i1 = Ingredient("SAUCE", "ketchup", 50)
        i2 = Ingredient("FILLING", "cutlet", 100)

        burger.set_buns(bun)
        burger.add_ingredient(i1)
        burger.add_ingredient(i2)

        price = burger.get_price()

        assert price == 350


    def test_get_receipt(self):
        burger = Burger()

        bun = Bun("white bun", 100)
        i1 = Ingredient("SAUCE", "ketchup", 50)

        burger.set_buns(bun)
        burger.add_ingredient(i1)

        receipt = burger.get_receipt()

        expected = (
            "(==== white bun ====)\n"
            "= sauce ketchup =\n"
            "(==== white bun ====)\n\n"
            "Price: 250"
        )

        assert receipt == expected


    def test_get_price_with_mocks(self):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = 100

        ingredient_1 = Mock()
        ingredient_1.get_price.return_value = 50

        ingredient_2 = Mock()
        ingredient_2.get_price.return_value = 100

        burger.set_buns(bun)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        assert burger.get_price() == 350


    @pytest.mark.parametrize("bun_price, ingredients_prices, expected_price", [
        (100, [50, 100], 350),
        (200, [], 400),
        (50, [25], 125)
    ])
    def test_get_price_parametrized(self, bun_price, ingredients_prices, expected_price):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = bun_price

        burger.set_buns(bun)

        for price in ingredients_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price
