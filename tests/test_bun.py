import pytest
from praktikum.bun import Bun


class TestBun:
    @pytest.mark.parametrize("name, price", [
        ("black bun", 100.0),
        ("white bun", 150.5),
        ("sesame bun", 200.0),
        ("", 0.0),                     
        ("special", -10.0)             
    ])
    def test_bun_creation_and_getters(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name
        assert bun.get_price() == price
        assert bun.name == name
        assert bun.price == price