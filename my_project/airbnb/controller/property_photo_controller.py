from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.property_photo_service import PropertyPhotoService


class PropertyPhotoController(BaseController):
    service_class = PropertyPhotoService
