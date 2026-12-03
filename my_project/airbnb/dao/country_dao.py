from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.country import Country


class CountryDAO(BaseDAO):
    model = Country
