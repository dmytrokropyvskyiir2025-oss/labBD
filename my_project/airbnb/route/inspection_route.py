from flask import Blueprint

from my_project.airbnb.controller.inspection_controller import InspectionController
from my_project.airbnb.route.crud import register_crud

inspection_bp = Blueprint("inspection", __name__, url_prefix="/api/inspections")
inspection_controller = InspectionController()

register_crud(inspection_bp, inspection_controller)
