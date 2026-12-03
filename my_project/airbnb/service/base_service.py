from sqlalchemy.exc import IntegrityError

from my_project.utils.errors import ApiError, translate_integrity_error
from my_project.utils.extensions import db


class BaseService:

    dao_class = None

    def __init__(self):
        self.dao = self.dao_class()

    def validate_create(self, fields):
        pass

    def validate_update(self, obj, fields):
        pass

    def get_all(self, filters=None):
        return self.dao.find_all()

    def get_by_id(self, item_id):
        obj = self.dao.find_by_id(item_id)
        if obj is None:
            raise ApiError(404, f"{self.dao.model.__name__} with id {item_id} not found")
        return obj

    def create(self, data):
        fields = self.dao.model.clean(data)
        self.validate_create(fields)
        try:
            obj = self.dao.create(**fields)
            self.commit()
        except IntegrityError as e:
            db.session.rollback()
            raise translate_integrity_error(e)
        return obj

    def update(self, item_id, data):
        obj = self.get_by_id(item_id)
        fields = self.dao.model.clean(data, partial=True)
        self.validate_update(obj, fields)
        try:
            self.dao.update(obj, fields)
            self.commit()
        except IntegrityError as e:
            db.session.rollback()
            raise translate_integrity_error(e)
        return obj

    def delete(self, item_id):
        obj = self.get_by_id(item_id)
        try:
            self.dao.delete(obj)
            self.commit()
        except IntegrityError as e:
            db.session.rollback()
            raise translate_integrity_error(e)

    def commit(self):
        try:
            db.session.commit()
        except IntegrityError as e:
            db.session.rollback()
            raise translate_integrity_error(e)
