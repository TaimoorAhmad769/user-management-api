from fastapi import APIRouter
from app import crud
from app.schemas import User


router = APIRouter()


@router.post("/users")
async def create_user(user: User):

    user_id = await crud.create_user(user.dict())

    return {
        "id": str(user_id)
    }


@router.get("/users")
async def get_users():

    users = await crud.get_users()

    return users


@router.get("/users/{id}")
async def get_user(id: str):

    user = await crud.get_user(id)

    return user


@router.put("/users/{id}")
async def update_user(id: str, data: dict):

    await crud.update_user(id, data)

    return {
        "message": "User updated"
    }


@router.delete("/users/{id}")
async def delete_user(id: str):

    await crud.delete_user(id)

    return {
        "message": "User deleted"
    }