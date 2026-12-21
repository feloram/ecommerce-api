from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from src.connections.postgresql import get_db
from src.schemas.analytics import (
    CatalogSummaryResponse,
    TopProductResponse,
)
from src.services.analytics_service import (
    get_catalog_summary_data,
    get_top_products_data,
)


router = APIRouter(tags=["Analytics"])


@router.get(
    "/analytics/catalog-summary",
    response_model=CatalogSummaryResponse,
)
def catalog_summary_endpoint(
    db: Session = Depends(get_db),
):
    return get_catalog_summary_data(db=db)


@router.get(
    "/analytics/top-products",
    response_model=list[TopProductResponse],
)
def top_products_endpoint(
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return get_top_products_data(
        db=db,
        limit=limit,
    )
