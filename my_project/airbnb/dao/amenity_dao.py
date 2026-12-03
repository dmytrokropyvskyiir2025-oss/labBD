from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.amenity import Amenity


class AmenityDAO(BaseDAO):
    model = Amenity
