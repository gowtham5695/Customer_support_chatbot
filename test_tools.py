
from tools import get_order_status, calculate_refund

print("========== ORDER STATUS ==========")
print(get_order_status(1052))

print("\n========== REFUND CHECK ==========")
print(calculate_refund(1053))

print("\n========== INVALID ORDER ==========")
print(get_order_status(9999))
