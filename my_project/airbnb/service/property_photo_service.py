from my_project.airbnb.dao.property_photo_dao import PropertyPhotoDAO
from my_project.airbnb.service.base_service import BaseService


class PropertyPhotoService(BaseService):
    dao_class = PropertyPhotoDAO

    def create(self, data):
        if data.get("is_cover") in (True, 1) and data.get("property_id") is not None:
            try:
                self.dao.reset_cover(int(data["property_id"]))
            except (TypeError, ValueError):
                pass
        return super().create(data)

    def update(self, item_id, data):
        obj = self.get_by_id(item_id)
        if data.get("is_cover") in (True, 1):
            self.dao.reset_cover(data.get("property_id", obj.property_id), except_photo_id=obj.photo_id)
        return super().update(item_id, data)
