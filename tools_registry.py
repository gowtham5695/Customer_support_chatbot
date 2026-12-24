
from .tools import get_order_status, calculate_refund

# Register all available Python tools

available_functions = {
    "get_order_status": get_order_status,
    "calculate_refund": calculate_refund
}


def execute_tool(tool_name, arguments):

    function = available_functions.get(tool_name)

    if function is None:
        return {
            "success": False,
            "message": f"Unknown tool: {tool_name}"
        }

    try:
        result = function(**arguments)
        return result

    except Exception as error:
        return {
            "success": False,
            "message": str(error)
        }
