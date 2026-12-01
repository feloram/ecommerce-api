from decimal import Decimal

from sqlalchemy import or_
from sqlalchemy.orm import Session

from src.models.product import Product
from src.models.vendor import Vendor


def create_product(db: Session, product_data, vendor_id: int):
    product = Product(
        name=product_data.name,
        description=product_data.description,
        price=product_data.price,
        stock=product_data.stock,
        vendor_id=vendor_id,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_all_products(
    db: Session,
    page: int = 1,
    page_size: int = 20,
    min_price: Decimal | None = None,
    max_price: Decimal | None = None,
    min_rating: Decimal | None = None,
    city: str | None = None,
    search: str | None = None,
    sort_by: str = "newest",
):
    query = (
        db.query(Product)
        .join(Vendor, Product.vendor_id == Vendor.id)
        .filter(Vendor.is_active.is_(True), Product.is_active.is_(True))
    )

    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    if min_rating is not None:
        query = query.filter(Product.rating >= min_rating)
    if city:
        query = query.filter(Vendor.city.ilike(city.strip()))
    if search:
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(Product.name.ilike(term), Product.description.ilike(term))
        )

    if sort_by == "price_asc":
        query = query.order_by(Product.price.asc(), Product.id.asc())
    elif sort_by == "price_desc":
        query = query.order_by(Product.price.desc(), Product.id.asc())
    elif sort_by == "sales_desc":
        query = query.order_by(Product.sales_count.desc(), Product.id.asc())
    elif sort_by == "rating_desc":
        query = query.order_by(Product.rating.desc(), Product.id.asc())
    else:
        query = query.order_by(Product.id.desc())

    return query.offset((page - 1) * page_size).limit(page_size).all()


def get_product_by_id(db: Session, product_id: int):
    return (
        db.query(Product)
        .join(Vendor, Product.vendor_id == Vendor.id)
        .filter(
            Product.id == product_id,
            Vendor.is_active.is_(True),
            Product.is_active.is_(True),
        )
        .first()
    )
