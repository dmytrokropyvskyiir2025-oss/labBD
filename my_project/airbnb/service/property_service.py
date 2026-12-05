from my_project.airbnb.dao.booking_request_dao import BookingRequestDAO
from my_project.airbnb.dao.inspection_dao import InspectionDAO
from my_project.airbnb.dao.property_dao import PropertyDAO
from my_project.airbnb.dao.property_photo_dao import PropertyPhotoDAO
from my_project.airbnb.service.base_service import BaseService

from decimal import Decimal, InvalidOperation

from my_project.airbnb.dao.amenity_dao import AmenityDAO
from my_project.utils.errors import ApiError


class PropertyService(BaseService):
    dao_class = PropertyDAO

    def __init__(self):
        super().__init__()
        self.property_photo_dao = PropertyPhotoDAO()
        self.booking_request_dao = BookingRequestDAO()
        self.amenity_dao = AmenityDAO()
        self.inspection_dao = InspectionDAO()

    def get_all(self, filters=None):
        filters = filters or {}
        try:
            clean = {k: int(filters[k]) for k in ("city_id", "type_id", "host_id") if k in filters}
            for k in ("min_price", "max_price"):
                if k in filters:
                    clean[k] = Decimal(filters[k])
        except (ValueError, InvalidOperation):
            raise ApiError(400, "Invalid filter value")
        if "is_active" in filters:
            flag = str(filters["is_active"]).lower()
            if flag not in ("true", "false", "1", "0"):
                raise ApiError(400, "is_active must be true or false")
            clean["is_active"] = flag in ("true", "1")
        return self.dao.search(**clean)

    def validate_create(self, fields):
        self._check_guests(fields)

    def validate_update(self, obj, fields):
        if "max_guests" in fields and fields["max_guests"] <= 0:
            raise ApiError(400, "max_guests must be positive")

    @staticmethod
    def _check_guests(fields):
        if fields["max_guests"] <= 0:
            raise ApiError(400, "max_guests must be positive")

    def get_amenities(self, item_id):
        return list(self.get_by_id(item_id).amenities)

    def get_all_with_amenities(self):
        return [(p, list(p.amenities)) for p in self.dao.find_all()]

    def add_amenity(self, item_id, amenity_id):
        prop = self.get_by_id(item_id)
        amenity = self.amenity_dao.find_by_id(amenity_id)
        if amenity is None:
            raise ApiError(404, f"Amenity with id {amenity_id} not found")
        if amenity in prop.amenities:
            raise ApiError(409, "Amenity is already linked to this property")
        prop.amenities.append(amenity)
        self.commit()
        return list(prop.amenities)

    def remove_amenity(self, item_id, amenity_id):
        prop = self.get_by_id(item_id)
        amenity = self.amenity_dao.find_by_id(amenity_id)
        if amenity is None or amenity not in prop.amenities:
            raise ApiError(404, "This amenity is not linked to the property")
        prop.amenities.remove(amenity)
        self.commit()
        return list(prop.amenities)

    def get_photos(self, item_id):
        self.get_by_id(item_id)
        return self.property_photo_dao.find_by(property_id=item_id)

    def get_all_with_photos(self):
        return [(parent, self.property_photo_dao.find_by(property_id=parent.property_id)) for parent in self.dao.find_all()]

    def get_booking_requests(self, item_id):
        self.get_by_id(item_id)
        return self.booking_request_dao.find_by(property_id=item_id)

    def get_all_with_booking_requests(self):
        return [(parent, self.booking_request_dao.find_by(property_id=parent.property_id)) for parent in self.dao.find_all()]

    def get_inspections(self, item_id):
        self.get_by_id(item_id)
        return self.inspection_dao.find_by(property_id=item_id)

    def get_all_with_inspections(self):
        return [(parent, self.inspection_dao.find_by(property_id=parent.property_id)) for parent in self.dao.find_all()]
