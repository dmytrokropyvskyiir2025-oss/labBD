from my_project.airbnb.dao.city_dao import CityDAO
from my_project.airbnb.dao.country_dao import CountryDAO
from my_project.airbnb.dao.user_dao import UserDAO
from my_project.airbnb.service.base_service import BaseService


class CountryService(BaseService):
    dao_class = CountryDAO

    def __init__(self):
        super().__init__()
        self.user_dao = UserDAO()
        self.city_dao = CityDAO()

    def get_users(self, item_id):
        self.get_by_id(item_id)
        return self.user_dao.find_by(country_id=item_id)

    def get_all_with_users(self):
        return [(parent, self.user_dao.find_by(country_id=parent.country_id)) for parent in self.dao.find_all()]

    def get_cities(self, item_id):
        self.get_by_id(item_id)
        return self.city_dao.find_by(country_id=item_id)

    def get_all_with_cities(self):
        return [(parent, self.city_dao.find_by(country_id=parent.country_id)) for parent in self.dao.find_all()]
