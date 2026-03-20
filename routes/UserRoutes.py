from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from controllers import UserController
from db import SessionLocal
import schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# create user
@router.post("/users")
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):
    add_user=UserController.create_user(db,user)
    if not add_user:
        raise HTTPException(status_code=404,detail="Email Alredy Exists")
    
    return add_user

# get all users
@router.get("/users")
def get_users(db:Session=Depends(get_db)):
    return UserController.get_users(db)

# get single user
@router.get("/users/{user_id}")
def get_user(user_id:int,db:Session=Depends(get_db)):
    user = UserController.get_user(db,user_id)

    if not user:
        raise HTTPException(status_code=404,detail="User Not Found")
    
    return user

# update user
@router.put("/users/{user_id}")
def update_user(user_id,user:schemas.UserUpdate,db:Session=Depends(get_db)):
    updated_user = UserController.update_user(db,user_id,user)

    if not updated_user:
        raise HTTPException(status_code=404,detail="User Not Found")
    
    return updated_user

# delete user
@router.delete("/users/{user_id}")
def delete_user(user_id:int,db:Session=Depends(get_db)):
    deleteUser = UserController.delete_user(db,user_id)

    if not deleteUser:
        raise HTTPException(status_code=404,detail="User Not Found")

    return {
        "message":"User Deleted Successfully ......!!"
    }