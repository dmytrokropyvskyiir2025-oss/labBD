from flask import jsonify
from my_project.airbnb.controller.base_controller import dtos, nest
from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.property_service import PropertyService


class PropertyController(BaseController):
    service_class = PropertyService

    def get_amenities(self, item_id):
        return jsonify(dtos(self.service.get_amenities(item_id)))

    def get_all_with_amenities(self):
        return jsonify(nest(self.service.get_all_with_amenities(), "amenities"))

    def add_amenity(self, item_id, amenity_id):
        return jsonify(dtos(self.service.add_amenity(item_id, amenity_id))), 201

    def remove_amenity(self, item_id, amenity_id):
        return jsonify(dtos(self.service.remove_amenity(item_id, amenity_id)))

    def get_photos(self, item_id):
        return jsonify(dtos(self.service.get_photos(item_id)))

    def get_all_with_photos(self):
        return jsonify(nest(self.service.get_all_with_photos(), "photos"))

    def get_booking_requests(self, item_id):
        return jsonify(dtos(self.service.get_booking_requests(item_id)))

    def get_all_with_booking_requests(self):
        return jsonify(nest(self.service.get_all_with_booking_requests(), "booking_requests"))

    def get_inspections(self, item_id):
        return jsonify(dtos(self.service.get_inspections(item_id)))

    def get_all_with_inspections(self):
        return jsonify(nest(self.service.get_all_with_inspections(), "inspections"))
