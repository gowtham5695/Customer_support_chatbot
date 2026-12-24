
from google import genai

from .config import api_key, model
from .tools_registry import execute_tool
from .schemas import OrderStatusRequest, RefundRequest


# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Conversation memory
previous_interaction_id = None


# Available Python tools
customer_support_tools = [
    {
        "type": "function",
        "name": "get_order_status",
        "description": "Get the current status and payment details of a customer order.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "integer",
                    "description": "Customer order ID"
                }
            },
            "required": ["order_id"]
        }
    },
    {
        "type": "function",
        "name": "calculate_refund",
        "description": "Check refund eligibility and amount for an order.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "integer",
                    "description": "Customer order ID"
                }
            },
            "required": ["order_id"]
        }
    }
]


def ask_customer_support(question):

    global previous_interaction_id

    print("\nPrevious interaction ID:", previous_interaction_id)

    # Step 1: Create a new interaction or continue the conversation
    interaction = client.interactions.create(
        model=model,
        input=question,
        tools=customer_support_tools,
        previous_interaction_id=previous_interaction_id,
        store=True
    )

    # Step 2: Process tool calls until Gemini produces a final answer
    while True:

        function_results = []

        for step in interaction.steps or []:

            if step.type != "function_call":
                continue

            print("\nFunction requested:", step.name)
            print("Arguments:", step.arguments)

            # Step 3: Validate tool arguments
            if step.name == "get_order_status":

                validated = OrderStatusRequest.model_validate(
                    step.arguments
                )

            elif step.name == "calculate_refund":

                validated = RefundRequest.model_validate(
                    step.arguments
                )

            else:
                raise ValueError(
                    f"Unsupported function: {step.name}"
                )

            # Step 4: Execute the Python function
            result = execute_tool(
                step.name,
                validated.model_dump()
            )

            print("Python tool result:", result)

            # Step 5: Prepare the function result
            function_results.append({
                "type": "function_result",
                "name": step.name,
                "call_id": step.id,
                "result": result
            })

        # Step 6: If there are no more tools, save conversation ID
        if not function_results:

            previous_interaction_id = interaction.id

            print(
                "\nSaving interaction ID:",
                previous_interaction_id
            )

            return interaction.output_text

        # Step 7: Send tool results back to Gemini
        interaction = client.interactions.create(
            model=model,
            previous_interaction_id=interaction.id,
            tools=customer_support_tools,
            input=function_results,
            store=True
        )


# Main application
if __name__ == "__main__":

    print("===== AI CUSTOMER SUPPORT =====")

    while True:

        question = input("\nEnter the Query: ").strip()

        if question.lower() in ["exit", "quit"]:

            print("Goodbye!")
            break

        if not question:
            continue

        try:

            answer = ask_customer_support(question)

            print("\n========== FINAL ANSWER ==========")
            print(answer)

        except Exception as error:

            print("\nApplication Error:", error)
