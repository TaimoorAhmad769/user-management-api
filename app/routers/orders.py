from fastapi import APIRouter


router = APIRouter()


@router.get("/orders")
async def get_orders():

    return {
        "message": "Getting all orders"
    }


@router.get("/orders/{order_id}")
async def get_order(order_id: int):

    return {
        "message": f"Getting order {order_id}"
    }


@router.post("/orders")
async def create_order(order: dict):

    return {
        "message": "Order created",
        "order": order
    }


@router.put("/orders/{order_id}")
async def update_order(order_id: int, order: dict):

    return {
        "message": f"Order {order_id} updated",
        "data": order
    }


@router.delete("/orders/{order_id}")
async def delete_order(order_id: int):

    return {
        "message": f"Order {order_id} deleted"
    }