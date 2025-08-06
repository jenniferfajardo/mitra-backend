from fastapi import APIRouter
from models.pocket_model import Pocket
from services.pocket_service import PocketService
from services.user_service import UserService
from models.user_model import User


routes_u=APIRouter(prefix="/user", tags=["User"])
routes_p=APIRouter(prefix="/pocket", tags=["Pocket"])

user_service=UserService()
user_model=User

pocket_service=PocketService()
pocket_model=Pocket

@routes_u.get("/get-users")
async def get_all_users():
    return await user_service.get_users()

@routes_u.get("/get-user/{user_id}")
async def get_user(user_id: int):
    return await user_service.get_user_by_id(user_id)

@routes_u.post("/create-user")
async def create_user(user: User):
    return await user_service.create_user(user)

@routes_u.patch("/change-password")
async def create_user(id: str, new_password:str):
    return await user_service.change_password(id,new_password)

@routes_u.patch("/change-status/{user_id}")
async def change_user_status(user_id: int):
    return await user_service.toggle_user_status(user_id)

@routes_u.put("/update-user/{user_id}")
async def update_user(user_id: int, user_data: User):
    return await user_service.update_user(user_id, user_data)

@routes_p.get("/")
async def get_pockets():
    return await pocket_service.get_pockets()

@routes_p.post("/")
async def create_pocket(pocket: Pocket):
    return await pocket_service.create_bolsillo(pocket)

@routes_p.get("/{user_id}")
async def get_pocket(user_id:int):
    return await pocket_service.get_pocket(user_id)