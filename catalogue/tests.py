from django.test import SimpleTestCase

class CatalogueTests(SimpleTestCase):
    def test_catalogue_contract(self):
        response = self.client.get("/books")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()["books"]), 2)
        self.assertEqual(response.json()["books"][0]["id"], "book-1")

    def test_unknown_and_method(self):
        self.assertEqual(self.client.get("/missing").status_code, 404)
        self.assertEqual(self.client.post("/books").status_code, 405)
