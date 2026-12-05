from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.inspection import Inspection


class InspectionDAO(BaseDAO):
    model = Inspection
