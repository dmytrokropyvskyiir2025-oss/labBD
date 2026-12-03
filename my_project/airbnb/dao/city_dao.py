from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.city import City


class CityDAO(BaseDAO):
    model = City
