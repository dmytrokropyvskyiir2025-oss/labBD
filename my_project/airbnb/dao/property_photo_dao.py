from my_project.airbnb.dao.base_dao import BaseDAO
from my_project.airbnb.domain.property_photo import PropertyPhoto
from my_project.utils.extensions import db


class PropertyPhotoDAO(BaseDAO):
    model = PropertyPhoto

    def reset_cover(self, property_id, except_photo_id=None):
        q = PropertyPhoto.query.filter(PropertyPhoto.property_id == property_id,
                                       PropertyPhoto.is_cover.is_(True))
        if except_photo_id is not None:
            q = q.filter(PropertyPhoto.photo_id != except_photo_id)
        q.update({PropertyPhoto.is_cover: False}, synchronize_session="fetch")
