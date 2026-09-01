class ListingFields:
    CATEGORIES = ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"]
    CITY = "Москва"
    UPDATED_CITY = "Казань"
    CONDITION_NEW = "Новый"
    CONDITION_USED = "Б/У"
    NAME = "Горный велосипед"
    UPDATED_NAME = "Горный велосипед с доставкой"
    DESCRIPTION = "Продаю горный велосипед, состояние отличное."
    UPDATED_DESCRIPTION = "Продаю горный велосипед, возможен торг."
    PRICE = 15000
    UPDATED_PRICE = 17500


class ListingData:
    def __init__(self, name, category, condition, city, description, price):
        self.name = name
        self.category = category
        self.condition = condition
        self.city = city
        self.description = description
        self.price = price

    def listing_fields(self) -> dict:
        return {
            "name": self.name,
            "category": self.category,
            "condition": self.condition,
            "city": self.city,
            "description": self.description,
            "price": self.price,
        }

    def to_dict(self) -> dict:
        """Multipart payload: every value is sent as a string."""
        return {field: str(value) for field, value in self.listing_fields().items()}
