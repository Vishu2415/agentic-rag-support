from langchain_core.tools import tool

@tool
def get_order_status(order_id: str) -> str:
    """Get the current status of an order given its order ID."""
    dummy_orders = {
        "12345": "Shipped - arriving in 2 days",
        "67890": "Processing - not yet shipped",
    }
    return dummy_orders.get(order_id, "Order ID not found")

if __name__ == "__main__":
    result = get_order_status.invoke("12345")
    print(result)