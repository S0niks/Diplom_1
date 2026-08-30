import pytest
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:

    # Тесты для set_buns
    def test_set_buns_sets_bun_reference_correctly(self):
        burger = Burger()
        bun = Bun("black bun", 100)
        burger.set_buns(bun)
        assert burger.bun == bun

    # Тесты для add_ingredient
    def test_add_ingredient_increases_list_length(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1

    def test_add_ingredient_appends_correct_element(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        burger.add_ingredient(ingredient)
        assert burger.ingredients[0] == ingredient

    # Тесты для remove_ingredient
    def test_remove_ingredient_decreases_list_length(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1

    def test_remove_ingredient_removes_correct_element(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.remove_ingredient(0)
        assert burger.ingredients[0] == ingredient2

    # Тесты для move_ingredient
    def test_move_ingredient_changes_positions_correctly_first_element(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == ingredient2

    def test_move_ingredient_changes_positions_correctly_second_element(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[1] == ingredient1

    # Параметризованный тест для get_price
    @pytest.mark.parametrize("bun_price, ingredients_prices, expected_total", [
        (100, [50, 75], 100*2 + 50 + 75),          # 325
        (200, [], 400),                            # только булочка
        (150, [30, 20, 10], 150*2 + 30 + 20 + 10), # 360
    ])
    def test_get_price_returns_correct_total(self, bun_price, ingredients_prices, expected_total):
        burger = Burger()
        bun = Bun("test bun", bun_price)
        burger.set_buns(bun)
        for price in ingredients_prices:
            ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "test", price)
            burger.add_ingredient(ingredient)
        assert burger.get_price() == expected_total

    # Параметризованный тест для get_receipt
    @pytest.mark.parametrize("bun_name, bun_price, ingredients_info, expected_receipt", [
        (
            "black bun", 100,
            [("sauce", "hot sauce", 50)],
            "(==== black bun ====)\n= sauce hot sauce =\n(==== black bun ====)\n\nPrice: 250"
        ),
        (
            "white bun", 200,
            [("sauce", "ketchup", 30), ("filling", "cutlet", 100)],
            "(==== white bun ====)\n= sauce ketchup =\n= filling cutlet =\n(==== white bun ====)\n\nPrice: 530"
        ),
        (
            "red bun", 150,
            [],
            "(==== red bun ====)\n(==== red bun ====)\n\nPrice: 300"
        ),
    ])
    def test_get_receipt_returns_correct_string(self, bun_name, bun_price, ingredients_info, expected_receipt):
        burger = Burger()
        bun = Bun(bun_name, bun_price)
        burger.set_buns(bun)
        for ing_type, ing_name, ing_price in ingredients_info:
            ingredient = Ingredient(ing_type, ing_name, ing_price)
            burger.add_ingredient(ingredient)
        assert burger.get_receipt() == expected_receipt

    # Тесты с моками для get_price
    def test_get_price_calls_bun_get_price_once(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.get_price()

        assert mock_bun.get_price.call_count == 1

    def test_get_price_calls_ingredient_get_price_once(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.get_price()

        assert mock_ingredient.get_price.call_count == 1

    def test_get_price_returns_correct_sum_with_mocks(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        price = burger.get_price()

        assert price == 100*2 + 50

    # Тесты с моками для get_receipt
    def test_get_receipt_calls_bun_get_name(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.get_receipt()

        assert mock_bun.get_name.call_count > 0

    def test_get_receipt_calls_ingredient_get_type(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.get_receipt()

        assert mock_ingredient.get_type.call_count > 0

    def test_get_receipt_calls_ingredient_get_name(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.get_receipt()

        assert mock_ingredient.get_name.call_count > 0

    def test_get_receipt_contains_bun_name(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        receipt = burger.get_receipt()

        assert "mock bun" in receipt

    def test_get_receipt_contains_ingredient_info(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        receipt = burger.get_receipt()

        assert "sauce mock sauce" in receipt

    def test_get_receipt_contains_price(self, mocker):
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        receipt = burger.get_receipt()

        assert "Price: 250" in receipt