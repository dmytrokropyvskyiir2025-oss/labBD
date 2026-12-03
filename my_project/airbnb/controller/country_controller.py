from flask import jsonify
from my_project.airbnb.controller.base_controller import dtos, nest
from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.country_service import CountryService


class CountryController(BaseController):
    service_class = CountryService

    def get_users(self, item_id):
        return jsonify(dtos(self.service.get_users(item_id)))

    def get_all_with_users(self):
        return jsonify(nest(self.service.get_all_with_users(), "users"))

    def get_cities(self, item_id):
        return jsonify(dtos(self.service.get_cities(item_id)))

    def get_all_with_cities(self):
        return jsonify(nest(self.service.get_all_with_cities(), "cities"))
