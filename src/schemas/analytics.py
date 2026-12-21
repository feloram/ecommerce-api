from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class CatalogSummaryResponse(BaseModel):
    active_products_count: int
    average_price: Decimal
    average_rating: Decimal
    total_sales_count: int


class TopProductResponse(BaseModel):
    id: int
    name: str
    price: Decimal
    rating: Decimal
    sales_count: int

    model_config = ConfigDict(from_attributes=True)
