from sqlalchemy import func, desc
from sqlalchemy.orm import Session

from src.models.product import Product
from src.models.vendor import Vendor


def get_catalog_summary(db: Session):
    result = (
        db.query(
            func.count(Product.id).label("active_products_count"),
            func.coalesce(func.avg(Product.price), 0).label("average_price"),
            func.coalesce(func.avg(Product.rating), 0).label("average_rating"),
            func.coalesce(func.sum(Product.sales_count), 0).label(
                "total_sales_count"
            ),
        )
        .join(Vendor, Product.vendor_id == Vendor.id)
        .filter(
            Product.is_active.is_(True),
            Vendor.is_active.is_(True),
        )
        .one()
    )

    return {
        "active_products_count": result.active_products_count,
        "average_price": result.average_price,
        "average_rating": result.average_rating,
        "total_sales_count": result.total_sales_count,
    }


def get_top_products(db: Session, limit: int = 10):
    return (
        db.query(Product)
        .join(Vendor, Product.vendor_id == Vendor.id)
        .filter(
            Product.is_active.is_(True),
            Vendor.is_active.is_(True),
        )
        .order_by(
            desc(Product.sales_count),
            Product.id.asc(),
        )
        .limit(limit)
        .all()
    )
