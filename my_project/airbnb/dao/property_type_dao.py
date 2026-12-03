from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.property_type import PropertyType


class PropertyTypeDAO(BaseDAO):
    model = PropertyType
