from bun import Bun


class TestBun:

    def test_bun_init(self):
        bun = Bun("white bun", 200)

        assert bun.name == "white bun"
        assert bun.price == 200


    def test_bun_get_name(self):
        bun = Bun("white bun", 200)

        assert bun.get_name() == "white bun"


    def test_bun_get_price(self):
        bun = Bun("white bun", 200)

        assert bun.get_price() == 200
    