from my_project.airbnb.dao.amenity_dao import AmenityDAO
from my_project.airbnb.service.base_service import BaseService


class AmenityService(BaseService):
    dao_class = AmenityDAO

    def get_properties(self, item_id):
        return list(self.get_by_id(item_id).properties)

    def get_all_with_properties(self):
        return [(a, list(a.properties)) for a in self.dao.find_all()]
