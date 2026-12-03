from flask import Blueprint

from my_project.airbnb.route.crud import register_crud
from my_project.airbnb.controller.property_photo_controller import PropertyPhotoController

property_photo_bp = Blueprint("property_photo", __name__, url_prefix="/api/property-photos")
property_photo_controller = PropertyPhotoController()


def _register():
    bp, c = property_photo_bp, property_photo_controller
    register_crud(bp, c)


_register()
