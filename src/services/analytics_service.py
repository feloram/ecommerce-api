from sqlalchemy.orm import Session
import logging
from src.connections.redis_cache import (
    get_cached_data,
    set_cached_data,
)

from src.repositories.analytics_repository import (
    get_catalog_summary,
    get_top_products,
)

logger = logging.getLogger(__name__)

def get_catalog_summary_data(db: Session):
    cache_key = "analytics:catalog-summary:v1"

    cached_data = get_cached_data(cache_key)

    if cached_data is not None:
        logger.info("Analytics cache HIT: %s", cache_key)
        return cached_data

    logger.info("Analytics cache MISS: %s", cache_key)

    data = get_catalog_summary(db)

    set_cached_data(cache_key, data)

    return data


def get_top_products_data(db: Session, limit: int = 10):
    cache_key = f"analytics:top-products:v1:limit:{limit}"

    cached_data = get_cached_data(cache_key)

    if cached_data is not None:
        logger.info("Analytics cache HIT: %s", cache_key)
        return cached_data

    logger.info("Analytics cache MISS: %s", cache_key)

    products = get_top_products(db=db, limit=limit)

    data = [
        {
            "id": product.id,
            "name": product.name,
            "price": str(product.price),
            "rating": str(product.rating),
            "sales_count": product.sales_count,
        }
        for product in products
    ]

    set_cached_data(cache_key, data)
    return data
