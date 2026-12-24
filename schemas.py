
from pydantic import BaseModel, Field


class OrderStatusRequest(BaseModel):
    order_id: int = Field(
        description="Unique customer order ID"
    )


class RefundRequest(BaseModel):
    order_id: int = Field(
        description="Order ID for refund eligibility check"
    )


class CustomerComplaint(BaseModel):
    complaint: str = Field(
        min_length=5,
        description="Customer complaint text"
    )
