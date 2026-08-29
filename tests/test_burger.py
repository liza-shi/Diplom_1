from unittest.mock import Mock
from praktikum.burger import Burger

def test_burger_init_bun_is_none_and_ingredients_empty():
    burger = Burger()

    assert burger.bun is None
    assert burger.ingredients == []
