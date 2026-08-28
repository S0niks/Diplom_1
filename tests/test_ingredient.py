import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "ketchup", 50.0),
        (INGREDIENT_TYPE_FILLING, "chicken", 150.5),
        (INGREDIENT_TYPE_SAUCE, "mayo", 20.0),
        (INGREDIENT_TYPE_FILLING, "", 0.0),
        (INGREDIENT_TYPE_SAUCE, "hot sauce", -10.0)
    ])
    def test_ingredient_get_type_returns_correct_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "ketchup", 50.0),
        (INGREDIENT_TYPE_FILLING, "chicken", 150.5),
        (INGREDIENT_TYPE_SAUCE, "mayo", 20.0),
        (INGREDIENT_TYPE_FILLING, "", 0.0),
        (INGREDIENT_TYPE_SAUCE, "hot sauce", -10.0)
    ])
    def test_ingredient_get_name_returns_correct_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "ketchup", 50.0),
        (INGREDIENT_TYPE_FILLING, "chicken", 150.5),
        (INGREDIENT_TYPE_SAUCE, "mayo", 20.0),
        (INGREDIENT_TYPE_FILLING, "", 0.0),
        (INGREDIENT_TYPE_SAUCE, "hot sauce", -10.0)
    ])
    def test_ingredient_get_price_returns_correct_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price