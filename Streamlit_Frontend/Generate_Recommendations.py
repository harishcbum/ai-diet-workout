import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from FastAPI_Backend.model import recommend

class Generator:

    def __init__(self, nutrition_input:list, ingredients:list=[], params:dict={'n_neighbors':5}):
        self.nutrition_input = nutrition_input
        self.ingredients = ingredients
        self.params = params

    def set_request(self, nutrition_input:list, ingredients:list, params:dict):
        self.nutrition_input = nutrition_input
        self.ingredients = ingredients
        self.params = params

    def generate(self):
        result = recommend(self.ingredients)
        return result