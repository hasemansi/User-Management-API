from sqlalchemy.orm import Session
import models,schemas

# add new user
def create_user(db:Session,user:schemas.UserCreate):
    existing_user=db.query(models.User).filter(models.User.email==user.email).first()

    if existing_user:
        return None
    
    new_user=models.User(
        name=user.name,
        email=user.email,
        password=user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# get all users
def get_users(db:Session):
    users=db.query(models.User).all()
    return users

# get user by id 
def get_user(db:Session,user_id:int):
    return db.query(models.User).filter(models.User.id==user_id).first()

# update user
def update_user(db:Session,user_id:int,userInfo:schemas.UserUpdate):
    user = get_user(db,user_id)

    if not user:
        return None

    if userInfo.name:
        user.name=userInfo.name

    if userInfo.email:
        user.email=userInfo.email

    if userInfo.password:
        user.password=userInfo.password

    db.commit()
    db.refresh(user)
    return user 

#delete user
def delete_user(db:Session,user_id:int):
    user = get_user(db,user_id)

    if not user :
        return None
    
    db.delete(user)
    db.commit()

