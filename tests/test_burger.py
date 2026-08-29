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