from my_project.airbnb.dao.city_dao import CityDAO
from my_project.airbnb.dao.property_dao import PropertyDAO
from my_project.airbnb.service.base_service import BaseService


class CityService(BaseService):
    dao_class = CityDAO

    def __init__(self):
        super().__init__()
        self.property_dao = PropertyDAO()

    def get_properties(self, item_id):
        self.get_by_id(item_id)
        return self.property_dao.find_by(city_id=item_id)

    def get_all_with_properties(self):
        return [(parent, self.property_dao.find_by(city_id=parent.city_id)) for parent in self.dao.find_all()]
