
from schemas import (
    OrderStatusRequest,
    RefundRequest,
    CustomerComplaint
)

# Valid order request
order = OrderStatusRequest(order_id=1052)
print(order)

# Valid refund request
refund = RefundRequest(order_id=1053)
print(refund)

# Valid complaint
complaint = CustomerComplaint(
    complaint="I have not received my refund"
)
print(complaint)

# Invalid complaint
try:
    bad_complaint = CustomerComplaint(
        complaint="Hi"
    )
except Exception as error:
    print("Validation error:", error)
