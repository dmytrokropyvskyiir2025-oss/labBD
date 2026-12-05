from flask import Blueprint

from my_project.airbnb.controller.routine_controller import RoutineController

routine_bp = Blueprint("routine", __name__, url_prefix="/api/routines")
routine_controller = RoutineController()

routine_bp.add_url_rule("/amenities", "insert_amenity",
                        routine_controller.insert_amenity, methods=["POST"])
routine_bp.add_url_rule("/property-amenities", "link_property_amenity",
                        routine_controller.link_property_amenity, methods=["POST"])
routine_bp.add_url_rule("/noname-amenities", "insert_noname_amenities",
                        routine_controller.insert_noname_amenities, methods=["POST"])
routine_bp.add_url_rule("/price-stat", "property_price_stat",
                        routine_controller.property_price_stat, methods=["GET"])
routine_bp.add_url_rule("/split-amenities", "split_amenities_random",
                        routine_controller.split_amenities_random, methods=["POST"])
