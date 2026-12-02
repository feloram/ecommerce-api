from fastapi import APIRouter, Depends, HTTPException, status,Query
from sqlalchemy.orm import Session
from decimal import Decimal
from typing import Literal

from src.connections.postgresql import get_db
from src.api.dependencies import get_current_user
from src.models.user import User
from src.schemas.product import ProductCreate, ProductResponse
from src.services.product_service import (register_product , list_products , get_product_details ,list_vendor_products)

router = APIRouter(
    tags=["Products"]
)

@router.post(
    "/vendors/{vendor_id}/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product_endpoint(
    vendor_id: int,
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    try:
        product = register_product(
            db=db,
            product_data=product_data,
            vendor_id=vendor_id,
            user_id=current_user.id
        )

        return product

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.get(
    "/vendors/{vendor_id}/products",
    response_model=list[ProductResponse],
)
def get_vendor_products_endpoint(
    vendor_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_vendor_products(
        db=db,
        vendor_id=vendor_id,
        page=page,
        page_size=page_size,
    )



@router.get("/products", response_model=list[ProductResponse])
def get_products_endpoint(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),

    min_price: Decimal | None = Query(None, ge=0),
    max_price: Decimal | None = Query(None, ge=0),

    min_rating: Decimal | None = Query(None, ge=0, le=5),

    city: str | None = Query(None, min_length=1, max_length=100),

    search: str | None = Query(None, min_length=1, max_length=150),

    sort_by: Literal[
        "newest",
        "price_asc",
        "price_desc",
        "sales_desc",
        "rating_desc"
    ] = "newest",

    db: Session = Depends(get_db),
):
    if min_price is not None and max_price is not None:
        if min_price > max_price:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="min_price cannot be greater than max_price",
            )

    return list_products(
        db=db,
        page=page,
        page_size=page_size,
        min_price=min_price,
        max_price=max_price,
        min_rating=min_rating,
        city=city,
        search=search,
        sort_by=sort_by,
    )


@router.get(
    "/products/{product_id}",
    response_model=ProductResponse
)
def get_product_endpoint(
    product_id: int,
    db: Session = Depends(get_db)
):

    try:
        return get_product_details(
            db,
            product_id
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )
