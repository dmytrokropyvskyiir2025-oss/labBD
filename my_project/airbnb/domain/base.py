from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from sqlalchemy import Boolean, Date, DateTime, Enum, Integer, Numeric

from my_project.utils.errors import ApiError
from my_project.utils.extensions import db


def _jsonable(value):
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, (datetime, date)):
        return value.isoformat(sep=" ") if isinstance(value, datetime) else value.isoformat()
    return value


class BaseModel(db.Model):

    __abstract__ = True

    hidden_fields = ()
    read_only_fields = ("created_at", "responded_at")
    optional_fields = ()

    @classmethod
    def columns(cls):
        return {c.name: c for c in cls.__table__.columns}

    @classmethod
    def writable_fields(cls):
        return [n for n, c in cls.columns().items()
                if not c.primary_key and n not in cls.read_only_fields]

    @classmethod
    def required_fields(cls):
        return [n for n in cls.writable_fields()
                if not cls.columns()[n].nullable
                and cls.columns()[n].default is None
                and cls.columns()[n].server_default is None
                and n not in cls.optional_fields]

    @classmethod
    def clean(cls, data, partial=False):
        cols = cls.columns()
        allowed = set(cls.writable_fields())
        unknown = set(data) - allowed
        if unknown:
            raise ApiError(400, f"Unknown or read-only fields: {sorted(unknown)}")
        if not partial:
            missing = [f for f in cls.required_fields() if f not in data]
            if missing:
                raise ApiError(400, f"Missing required fields: {missing}")
        return {k: cls._coerce(cols[k], v) for k, v in data.items()}

    @staticmethod
    def _coerce(col, value):
        if value is None:
            if not col.nullable:
                raise ApiError(400, f"Field '{col.name}' cannot be null")
            return None
        try:
            t = col.type
            if isinstance(t, Boolean):
                if value not in (True, False, 0, 1):
                    raise ValueError("expected boolean")
                return bool(value)
            if isinstance(t, Enum):
                value = str(value).upper()
                if value not in t.enums:
                    raise ValueError(f"expected one of {list(t.enums)}")
                return value
            if isinstance(t, Integer):
                if isinstance(value, bool):
                    raise ValueError("expected integer")
                return int(value)
            if isinstance(t, Numeric):
                return Decimal(str(value))
            if isinstance(t, DateTime):
                return datetime.fromisoformat(str(value))
            if isinstance(t, Date):
                return date.fromisoformat(str(value))
            value = str(value)
            if getattr(t, "length", None) and len(value) > t.length:
                raise ValueError(f"max length is {t.length}")
            return value
        except (ValueError, InvalidOperation) as e:
            raise ApiError(400, f"Invalid value for '{col.name}': {e}")

    def put_into_dto(self):
        return {name: _jsonable(getattr(self, name))
                for name in self.columns() if name not in self.hidden_fields}
