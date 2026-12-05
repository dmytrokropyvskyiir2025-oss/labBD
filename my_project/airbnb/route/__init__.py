from my_project.airbnb.route.country_route import country_bp
from my_project.airbnb.route.city_route import city_bp
from my_project.airbnb.route.user_route import user_bp
from my_project.airbnb.route.user_account_route import user_account_bp
from my_project.airbnb.route.property_type_route import property_type_bp
from my_project.airbnb.route.amenity_route import amenity_bp
from my_project.airbnb.route.property_route import property_bp
from my_project.airbnb.route.property_photo_route import property_photo_bp
from my_project.airbnb.route.booking_request_route import booking_request_bp
from my_project.airbnb.route.payment_route import payment_bp
from my_project.airbnb.route.payout_route import payout_bp
from my_project.airbnb.route.review_route import review_bp

from my_project.airbnb.route.inspection_route import inspection_bp
from my_project.airbnb.route.routine_route import routine_bp


def register_routes(app):
    app.register_blueprint(country_bp)
    app.register_blueprint(city_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(user_account_bp)
    app.register_blueprint(property_type_bp)
    app.register_blueprint(amenity_bp)
    app.register_blueprint(property_bp)
    app.register_blueprint(property_photo_bp)
    app.register_blueprint(booking_request_bp)
    app.register_blueprint(payment_bp)
    app.register_blueprint(payout_bp)
    app.register_blueprint(review_bp)
    app.register_blueprint(inspection_bp)
    app.register_blueprint(routine_bp)
