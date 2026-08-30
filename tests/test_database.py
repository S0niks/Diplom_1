import pytest
from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:

    # Проверка количества булочек
    def test_available_buns_returns_three_buns(self):
        db = Database()
        buns = db.available_buns()
        assert len(buns) == 3

    # Проверка названий булочек
    @pytest.mark.parametrize("index, expected_name", [
        (0, "black bun"),
        (1, "white bun"),
        (2, "red bun"),
    ])
    def test_available_buns_returns_correct_name_by_index(self, index, expected_name):
        db = Database()
        buns = db.available_buns()
        assert buns[index].get_name() == expected_name

    # Проверка цен булочек
    @pytest.mark.parametrize("index, expected_price", [
        (0, 100),
        (1, 200),
        (2, 300),
    ])
    def test_available_buns_returns_correct_price_by_index(self, index, expected_price):
        db = Database()
        buns = db.available_buns()
        assert buns[index].get_price() == expected_price

    # Проверка количества ингредиентов
    def test_available_ingredients_returns_six_ingredients(self):
        db = Database()
        ingredients = db.available_ingredients()
        assert len(ingredients) == 6

    # Проверка типов ингредиентов
    @pytest.mark.parametrize("index, expected_type", [
        (0, INGREDIENT_TYPE_SAUCE),
        (1, INGREDIENT_TYPE_SAUCE),
        (2, INGREDIENT_TYPE_SAUCE),
        (3, INGREDIENT_TYPE_FILLING),
        (4, INGREDIENT_TYPE_FILLING),
        (5, INGREDIENT_TYPE_FILLING),
    ])
    def test_available_ingredients_returns_correct_type_by_index(self, index, expected_type):
        db = Database()
        ingredients = db.available_ingredients()
        assert ingredients[index].get_type() == expected_type

    # Проверка названий ингредиентов
    @pytest.mark.parametrize("index, expected_name", [
        (0, "hot sauce"),
        (1, "sour cream"),
        (2, "chili sauce"),
        (3, "cutlet"),
        (4, "dinosaur"),
        (5, "sausage"),
    ])
    def test_available_ingredients_returns_correct_name_by_index(self, index, expected_name):
        db = Database()
        ingredients = db.available_ingredients()
        assert ingredients[index].get_name() == expected_name

    # Проверка цен ингредиентов
    @pytest.mark.parametrize("index, expected_price", [
        (0, 100),
        (1, 200),
        (2, 300),
        (3, 100),
        (4, 200),
        (5, 300),
    ])
    def test_available_ingredients_returns_correct_price_by_index(self, index, expected_price):
        db = Database()
        ingredients = db.available_ingredients()
        assert ingredients[index].get_price() == expected_price