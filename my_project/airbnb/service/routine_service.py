from my_project.airbnb.dao.routine_dao import RoutineDAO
from my_project.utils.errors import ApiError

STAT_KINDS = ("MAX", "MIN", "SUM", "AVG")


class RoutineService:

    def __init__(self):
        self.dao = RoutineDAO()

    @staticmethod
    def _text(data, key):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ApiError(400, f"Field '{key}' is required and must be a non-empty string")
        return value.strip()

    def insert_amenity(self, data):
        return self.dao.insert_amenity(self._text(data, "name"))[0]

    def link_property_amenity(self, data):
        title = self._text(data, "property_title")
        amenity = self._text(data, "amenity_name")
        return self.dao.link_property_amenity(title, amenity)[0]

    def insert_noname_amenities(self):
        return self.dao.insert_noname_amenities()

    def property_price_stat(self, kind):
        kind = (kind or "").upper()
        if kind not in STAT_KINDS:
            raise ApiError(400, f"Parameter 'kind' must be one of {list(STAT_KINDS)}")
        return self.dao.property_price_stat(kind)[0]

    def split_amenities_random(self):
        return self.dao.split_amenities_random()[0]
