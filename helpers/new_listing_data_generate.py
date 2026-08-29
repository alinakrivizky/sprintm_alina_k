from data.data_listing import ListingData, ListingFields


class GenerateListingData:
    @staticmethod
    def generate_listing_data(category=ListingFields.CATEGORIES[0]):
        return ListingData(
            name=ListingFields.NAME,
            category=category,
            condition=ListingFields.CONDITION_NEW,
            city=ListingFields.CITY,
            description=ListingFields.DESCRIPTION,
            price=ListingFields.PRICE,
        )
