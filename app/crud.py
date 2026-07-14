from app.database import users_collection


# CREATE
async def create_user(user):

    result = await users_collection.insert_one(user)

    return result.inserted_id



# READ ALL
async def get_users():

    users = []

    cursor = users_collection.find()

    async for user in cursor:
        users.append(user)

    return users



# READ ONE
async def get_user(user_id):

    user = await users_collection.find_one(
        {
            "_id": user_id
        }
    )

    return user



# UPDATE
async def update_user(user_id, data):

    result = await users_collection.update_one(
        {
            "_id": user_id
        },
        {
            "$set": data
        }
    )

    return result



# DELETE
async def delete_user(user_id):

    result = await users_collection.delete_one(
        {
            "_id": user_id
        }
    )

    return result