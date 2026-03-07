import sys
import os

# Allow access to FastAPI_Backend folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from FastAPI_Backend.model import recommend


class Generator:

    def __init__(self, nutrition_input: list, ingredients: list = [], params: dict = {'n_neighbors': 5}):
        self.nutrition_input = nutrition_input
        self.ingredients = ingredients
        self.params = params

    def set_request(self, nutrition_input: list, ingredients: list, params: dict):
        self.nutrition_input = nutrition_input
        self.ingredients = ingredients
        self.params = params

    def generate(self):
        try:
            # Call recommendation model
            result = recommend(self.ingredients)

            # If result is already Python data (list/dict), return directly
            return result

        except Exception as e:
            # Return error safely so Streamlit doesn't crash
            return {"error": str(e)}