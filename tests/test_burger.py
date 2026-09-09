import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestBurger:

    def test_set_buns_bun_price_used_in_burger_price(self):
        burger = Burger()
        bun_mock = Mock(spec=Bun)
        bun_mock.get_price.return_value = 100

        burger.set_buns(bun_mock)

        assert burger.get_price() == 200

    def test_add_ingredient_ingredient_price_added_to_burger_price(self):
        burger = Burger()

        bun_mock = Mock(spec=Bun)
        bun_mock.get_price.return_value = 100

        ingredient_mock = Mock(spec=Ingredient)
        ingredient_mock.get_price.return_value = 50

        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)

        assert burger.get_price() == 250

    def test_remove_ingredient_removed_ingredient_not_in_price(self):
        burger = Burger()

        bun_mock = Mock(spec=Bun)
        bun_mock.get_price.return_value = 100

        ingredient_1 = Mock(spec=Ingredient)
        ingredient_1.get_price.return_value = 50

        ingredient_2 = Mock(spec=Ingredient)
        ingredient_2.get_price.return_value = 75

        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        burger.remove_ingredient(0)

        assert burger.get_price() == 275

    @pytest.mark.parametrize('index, new_index, expected_order', [(0, 2, ['two', 'three', 'one']), (2, 0, ['three', 'one', 'two']), (0, 1, ['two', 'one', 'three'])])
    def test_move_ingredient_changes_ingredient_order(self, index, new_index, expected_order):
        burger = Burger()

        bun_mock = Mock(spec=Bun)
        bun_mock.get_name.return_value = 'black bun'
        bun_mock.get_price.return_value = 0

        ingredients = []

        for name in ['one', 'two', 'three']:
            ingredient = Mock(spec=Ingredient)
            ingredient.get_type.return_value = 'FILLING'
            ingredient.get_name.return_value = name
            ingredient.get_price.return_value = 0
            ingredients.append(ingredient)

        burger.set_buns(bun_mock)

        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        burger.move_ingredient(index, new_index)

        receipt = burger.get_receipt()
        ingredient_lines = receipt.splitlines()[1:4]

        assert ingredient_lines == [f'= filling {name} =' for name in expected_order]

    def test_get_price_returns_total_price(self):
        burger = Burger()

        bun_mock = Mock(spec=Bun)
        bun_mock.get_price.return_value = 100

        ingredient_1 = Mock(spec=Ingredient)
        ingredient_1.get_price.return_value = 50

        ingredient_2 = Mock(spec=Ingredient)
        ingredient_2.get_price.return_value = 75

        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        assert burger.get_price() == 325

    def test_get_receipt_returns_correct_receipt(self):
        burger = Burger()

        bun_mock = Mock(spec=Bun)
        bun_mock.get_name.return_value = 'black bun'
        bun_mock.get_price.return_value = 100

        ingredient_1 = Mock(spec=Ingredient)
        ingredient_1.get_type.return_value = 'SAUCE'
        ingredient_1.get_name.return_value = 'sour cream'
        ingredient_1.get_price.return_value = 50

        ingredient_2 = Mock(spec=Ingredient)
        ingredient_2.get_type.return_value = 'FILLING'
        ingredient_2.get_name.return_value = 'cutlet'
        ingredient_2.get_price.return_value = 75

        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        expected_receipt = (
            '(==== black bun ====)\n'
            '= sauce sour cream =\n'
            '= filling cutlet =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 325'
        )

        assert burger.get_receipt() == expected_receipt