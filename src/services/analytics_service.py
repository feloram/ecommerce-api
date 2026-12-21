from sqlalchemy.orm import Session

from src.repositories.analytics_repository import (
    get_catalog_summary,
    get_top_products,
)


def get_catalog_summary_data(db: Session):
    return get_catalog_summary(db)


def get_top_products_data(db: Session, limit: int = 10):
    return get_top_products(db=db, limit=limit)
