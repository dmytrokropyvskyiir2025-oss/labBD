from flask import jsonify, request

from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.routine_service import RoutineService


class RoutineController:

    def __init__(self):
        self.service = RoutineService()

    def insert_amenity(self):
        return jsonify(self.service.insert_amenity(BaseController.json_body())), 201

    def link_property_amenity(self):
        return jsonify(self.service.link_property_amenity(BaseController.json_body())), 201

    def insert_noname_amenities(self):
        return jsonify(self.service.insert_noname_amenities()), 201

    def property_price_stat(self):
        return jsonify(self.service.property_price_stat(request.args.get("kind")))

    def split_amenities_random(self):
        return jsonify(self.service.split_amenities_random()), 201
