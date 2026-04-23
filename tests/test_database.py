from database import Database

class TestDatabase:

    def test_database_buns(self):
        db = Database()
        buns = db.available_buns()

        assert len(buns) == 3


    def test_database_ingredients(self):
        db = Database()
        ingredients = db.available_ingredients()

        assert len(ingredients) == 6
    