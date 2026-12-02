from sqlalchemy.orm import Session

from src.repositories.vendor_repository import (
    get_vendor_by_user_id,
    create_vendor,
    get_vendor_by_id
)


def register_vendor(db: Session, vendor_data, user_id: int):

    existing_vendor = get_vendor_by_user_id(
        db,
        user_id
    )

    if existing_vendor:
        raise ValueError("User already has a vendor")

    vendor = create_vendor(
        db=db,
        name=vendor_data.name,
        description=vendor_data.description,
        user_id=user_id,
        city=vendor_data.city,
    )

    return vendor

def get_vendor_details(db: Session, vendor_id: int):
    vendor = get_vendor_by_id(db, vendor_id)

    if not vendor:
        raise ValueError("Vendor not found")

    return vendor
