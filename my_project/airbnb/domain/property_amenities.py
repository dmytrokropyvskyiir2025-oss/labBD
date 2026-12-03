from my_project.utils.extensions import db

property_amenities = db.Table(
    "property_amenities",
    db.Column("property_id", db.Integer, db.ForeignKey("properties.property_id"), primary_key=True),
    db.Column("amenity_id", db.Integer, db.ForeignKey("amenities.amenity_id"), primary_key=True),
)
