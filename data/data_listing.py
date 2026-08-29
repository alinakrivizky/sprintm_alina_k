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

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "condition": self.condition,
            "city": self.city,
            "description": self.description,
            "price": str(self.price),
        }
