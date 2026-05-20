import asyncio
from sqlalchemy.orm import Session
from src.models.product import Product
from src.cache.redis_cache import get_cache, set_cache


class ProductService:

    @staticmethod
    async def get_products(db: Session):
        cached = get_cache("products")

        if cached:
            return cached

        await asyncio.sleep(0.1)

        products = db.query(Product).all()

        result = [
            {
                "id": p.id,
                "name": p.name,
                "price": p.price
            }
            for p in products
        ]

        set_cache("products", result)

        return result

@staticmethod
async def create_product(db: Session, data: dict):
    product = Product(**data)

    db.add(product)
    db.commit()
    db.refresh(product)

    redis_key = "products"
    set_cache(redis_key, [])

    return product