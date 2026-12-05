from my_project.airbnb.controller.base_controller import BaseController
from my_project.airbnb.service.inspection_service import InspectionService


class InspectionController(BaseController):
    service_class = InspectionService
