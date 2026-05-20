from pydantic import BaseModel  # type: ignore[import]


class ProductCreate(BaseModel):
    name: str
    price: float


class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True