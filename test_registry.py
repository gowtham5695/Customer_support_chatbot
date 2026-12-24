
from tools_registry import execute_tool

print("========== TEST 1 ==========")

result = execute_tool(
    "get_order_status",
    {"order_id": 1052}
)

print(result)


print("\n========== TEST 2 ==========")

result = execute_tool(
    "calculate_refund",
    {"order_id": 1053}
)

print(result)


print("\n========== TEST 3 ==========")

result = execute_tool(
    "unknown_tool",
    {}
)

print(result)
