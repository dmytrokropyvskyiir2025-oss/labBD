from my_project.utils.procedures import call_procedure


class RoutineDAO:

    def insert_amenity(self, name):
        return call_procedure("sp_insert_amenity", (name,))

    def link_property_amenity(self, property_title, amenity_name):
        return call_procedure("sp_link_property_amenity", (property_title, amenity_name))

    def insert_noname_amenities(self):
        return call_procedure("sp_insert_noname_amenities")

    def property_price_stat(self, kind):
        return call_procedure("sp_property_price_stat", (kind,))

    def split_amenities_random(self):
        return call_procedure("sp_split_amenities_random")
