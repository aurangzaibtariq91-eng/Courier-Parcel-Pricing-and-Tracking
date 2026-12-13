
class Pricing:

    BASE_CHARGES = 150
    PER_KG_CHARGES = 50

    @staticmethod
    def calculate_price(weight, delivery_type="standard"):

        price = Pricing.BASE_CHARGES + (weight * Pricing.PER_KG_CHARGES)

        if delivery_type == "express":
            price += 100

        return price
