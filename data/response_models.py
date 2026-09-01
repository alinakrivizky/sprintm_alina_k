from pydantic import BaseModel, ConfigDict


class ListingResponse(BaseModel):
    model_config = ConfigDict(strict=True)

    id: int
    name: str
    category: str
    condition: str
    city: str
    description: str
    price: int
    owner: int
    createdAt: str
    updatedAt: str
    img1: str | None
    img2: str | None
    img3: str | None
    isFavorite: bool | None

    def listing_fields(self) -> dict:
        return self.model_dump(
            include={"name", "category", "condition", "city", "description", "price"}
        )
