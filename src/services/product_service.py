from sqlalchemy.orm import Session
from decimal import Decimal

from src.repositories.product_repository import ( create_product,get_all_products,get_product_by_id, get_products_by_vendor)
from src.repositories.vendor_repository import (get_vendor_by_user_id,get_vendor_by_id)

def register_product(db: Session , product_data , vendor_id: int , user_id: int):
     vendor = get_vendor_by_user_id(db , user_id)

     if not vendor or vendor.id != vendor_id:
        raise ValueError("Vendor not found or access denied")

     if not vendor.is_active:
        raise ValueError("Vendor is inactive")

     return create_product(db=db , product_data=product_data , vendor_id=vendor_id)

def list_products(db: Session, page: int = 1, page_size: int = 20,
        min_price: Decimal | None = None,max_price: Decimal | None = None,
        min_rating: Decimal | None = None,
        city: str | None = None,
        search: str | None = None,
        sort_by: str = "newest",
):

    return get_all_products(db=db,page=page,page_size=page_size,
        min_price=min_price,max_price=max_price,
        min_rating=min_rating,
        city=city,
        search=search,
        sort_by=sort_by,
        )


def get_product_details(db: Session, product_id: int):

    product = get_product_by_id(db , product_id)

    if not product:
        raise ValueError("Product not found")

    return product


def list_vendor_products(
    db: Session,
    vendor_id: int,
    page: int = 1,
    page_size: int = 20,
):
    vendor = get_vendor_by_id(db, vendor_id)

    if not vendor:
        raise ValueError("Vendor not found")

    return get_products_by_vendor(
        db=db,
        vendor_id=vendor_id,
        page=page,
        page_size=page_size,
    )