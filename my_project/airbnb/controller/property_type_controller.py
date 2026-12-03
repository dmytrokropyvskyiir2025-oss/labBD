from flask import jsonify
from my_project.airbnb.controller.base_controller import dtos, nest
from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.property_type_service import PropertyTypeService


class PropertyTypeController(BaseController):
    service_class = PropertyTypeService

    def get_properties(self, item_id):
        return jsonify(dtos(self.service.get_properties(item_id)))

    def get_all_with_properties(self):
        return jsonify(nest(self.service.get_all_with_properties(), "properties"))
