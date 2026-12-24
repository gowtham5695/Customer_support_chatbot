
# Temporary mock customer order database

orders = {
    1052: {
        "customer": "Gowtham",
        "amount": 2000,
        "status": "Shipped",
        "payment_status": "Paid"
    },
    1053: {
        "customer": "Ravi",
        "amount": 1500,
        "status": "Delivered",
        "payment_status": "Paid"
    },
    1054: {
        "customer": "Priya",
        "amount": 3000,
        "status": "Processing",
        "payment_status": "Paid"
    }
}


def get_order_status(order_id):
    order = orders.get(order_id)

    if order is None:
        return {
            "success": False,
            "message": "Order not found"
        }

    return {
        "success": True,
        "order_id": order_id,
        "details": order
    }


def calculate_refund(order_id):
    order = orders.get(order_id)

    if order is None:
        return {
            "success": False,
            "message": "Order not found"
        }

    if order["status"] != "Delivered":
        return {
            "success": False,
            "message": "Refund is not currently eligible"
        }

    return {
        "success": True,
        "order_id": order_id,
        "refund_amount": order["amount"],
        "message": "Eligible for refund review"
    }
