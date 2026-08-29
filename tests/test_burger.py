import pytest
from unittest.mock import Mock
from praktikum.burger import Burger

def test_burger_init_bun_is_none_and_ingredients_empty():
    burger = Burger()

    assert burger.bun is None
    assert burger.ingredients == []

def test_set_buns_sets_bun():
    burger = Burger()
    bun_mock = Mock()
    burger.set_buns(bun_mock)

    assert burger.bun == bun_mock

def test_add_ingredient_adds_ingredient():
    burger = Burger()
    ingredient_mock = Mock()
    burger.add_ingredient(ingredient_mock)

    assert burger.ingredients == [ingredient_mock]

def test_remove_ingredient_removes_ingredient_by_index():
    burger = Burger()
    ingredient_1 = Mock()
    ingredient_2 = Mock()
    ingredient_3 = Mock()

    burger.ingredients = [ingredient_1, ingredient_2, ingredient_3]
    burger.remove_ingredient(1)

    assert burger.ingredients == [ingredient_1, ingredient_3]

@pytest.mark.parametrize('index, new_index, expected_order',
    [
        (0, 2, [1, 2, 0]),
        (2, 0, [2, 0, 1]),
        (0, 1, [1, 0, 2]),
    ]
)

def test_move_ingredient_moves_ingredient_to_new_index(index, new_index, expected_order):
    burger = Burger()
    ingredients = [Mock(), Mock(), Mock()]
    burger.ingredients = ingredients.copy()
    burger.move_ingredient(index, new_index)

    assert burger.ingredients == [ingredients[i] for i in expected_order]

def test_get_price_returns_total_price():
    burger = Burger()

    bun_mock = Mock()
    bun_mock.get_price.return_value = 100

    ingredient_1 = Mock()
    ingredient_1.get_price.return_value = 50

    ingredient_2 = Mock()
    ingredient_2.get_price.return_value = 75

    burger.set_buns(bun_mock)
    burger.add_ingredient(ingredient_1)
    burger.add_ingredient(ingredient_2)

    result = burger.get_price()

    assert result == 325

def test_get_receipt_returns_correct_receipt():
    burger = Burger()

    bun_mock = Mock()
    bun_mock.get_name.return_value = 'black bun'
    bun_mock.get_price.return_value = 100

    ingredient_1 = Mock()
    ingredient_1.get_type.return_value = 'SAUCE'
    ingredient_1.get_name.return_value = 'sour cream'
    ingredient_1.get_price.return_value = 50

    ingredient_2 = Mock()
    ingredient_2.get_type.return_value = 'FILLING'
    ingredient_2.get_name.return_value = 'cutlet'
    ingredient_2.get_price.return_value = 75

    burger.set_buns(bun_mock)
    burger.add_ingredient(ingredient_1)
    burger.add_ingredient(ingredient_2)

    result = burger.get_receipt()

    expected_receipt = (
        '(==== black bun ====)\n'
        '= sauce sour cream =\n'
        '= filling cutlet =\n'
        '(==== black bun ====)\n'
        '\n'
        'Price: 325'
    )

    assert result == expected_receipt