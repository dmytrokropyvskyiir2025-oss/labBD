from my_project.airbnb.dao.inspection_dao import InspectionDAO
from my_project.airbnb.service.base_service import BaseService


class InspectionService(BaseService):
    dao_class = InspectionDAO
