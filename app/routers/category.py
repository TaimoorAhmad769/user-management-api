from fastapi import APIRouter


router = APIRouter()


@router.get("/categories")
async def get_categories():

    return {
        "message": "Getting all categories"
    }


@router.get("/categories/{category_id}")
async def get_category(category_id: int):

    return {
        "message": f"Getting category {category_id}"
    }


@router.post("/categories")
async def create_category(category: dict):

    return {
        "message": "Category created",
        "category": category
    }


@router.put("/categories/{category_id}")
async def update_category(category_id: int, category: dict):

    return {
        "message": f"Category {category_id} updated",
        "category": category
    }


@router.delete("/categories/{category_id}")
async def delete_category(category_id: int):

    return {
        "message": f"Category {category_id} deleted"
    }