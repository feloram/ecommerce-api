from sqlalchemy import String, Boolean, ForeignKey, Numeric, Integer
from sqlalchemy.orm import Mapped, mapped_column

from src.connections.postgresql import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    price: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    stock: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    # Aggregate rating on a 0..5 scale; 0 means no rating yet.
    rating: Mapped[float] = mapped_column(
        Numeric(3, 2), default=0, server_default="0", nullable=False
    )

    # Number of sold units. Must be updated by the completed-order workflow.
    sales_count: Mapped[int] = mapped_column(
        Integer, default=0, server_default="0", nullable=False
    )

    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.id"), nullable=False, index=True
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )
