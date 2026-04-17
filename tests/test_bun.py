from bun import Bun

def test_bun_init():
    bun = Bun("white bun", 200)

    assert bun.name == "white bun"
    assert bun.price == 200

def test_bun_get_name():
    bun = Bun("white bun", 200)

    assert bun.get_name() == "white bun"

def test_bun_get_price():
    bun = Bun("white bun", 200)

    assert bun.get_price() == 200
    