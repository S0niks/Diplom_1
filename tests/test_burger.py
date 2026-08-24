import pytest
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        bun = Bun("black bun", 100)
        burger.set_buns(bun)
        assert burger.bun == bun
        assert burger.bun.get_name() == "black bun"

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    def test_remove_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient2

    def test_move_ingredient(self):
        burger = Burger()
        ingredient1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 150)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        # перемещаем элемент с индексом 0 на позицию 1
        burger.move_ingredient(0, 1)
        assert burger.ingredients[0] == ingredient2
        assert burger.ingredients[1] == ingredient1


    @pytest.mark.parametrize("bun_price, ingredients_prices, expected_total", [
        (100, [50, 75], 100*2 + 50 + 75),          # 325
        (200, [], 400),                            # только булочка
        (150, [30, 20, 10], 150*2 + 30 + 20 + 10), # 60
    ])
    def test_get_price(self, bun_price, ingredients_prices, expected_total):
        burger = Burger()
        # создаём булочку с заданной ценой
        bun = Bun("test bun", bun_price)
        burger.set_buns(bun)

        # добавляем ингредиенты с заданными ценами
        for price in ingredients_prices:
            ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "test", price)
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_total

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
    def test_get_receipt(self, bun_name, bun_price, ingredients_info, expected_receipt):
        burger = Burger()
        bun = Bun(bun_name, bun_price)
        burger.set_buns(bun)

        for ing_type, ing_name, ing_price in ingredients_info:
            ingredient = Ingredient(ing_type, ing_name, ing_price)
            burger.add_ingredient(ingredient)

        assert burger.get_receipt() == expected_receipt

    
    def test_get_price_calls_bun_and_ingredient_methods(self, mocker):
        # мок для булочки
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_price.return_value = 100
        mock_bun.get_name.return_value = "mock bun"

        # мок для ингредиента
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_price.return_value = 50
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        price = burger.get_price()

        mock_bun.get_price.assert_called_once()
        mock_ingredient.get_price.assert_called_once()
        assert price == 100*2 + 50

    def test_get_receipt_calls_bun_and_ingredient_methods(self, mocker):
        # мокаем булочку
        mock_bun = mocker.Mock(spec=Bun)
        mock_bun.get_name.return_value = "mock bun"
        mock_bun.get_price.return_value = 100

        # мокаем ингредиент
        mock_ingredient = mocker.Mock(spec=Ingredient)
        mock_ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_ingredient.get_name.return_value = "mock sauce"
        mock_ingredient.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        receipt = burger.get_receipt()

        mock_bun.get_name.assert_called()
        mock_ingredient.get_type.assert_called()
        mock_ingredient.get_name.assert_called()

        assert "mock bun" in receipt
        assert "sauce mock sauce" in receipt
        assert "Price: 250" in receipt
