from datetime import datetime, timedelta
import uuid
from fastapi import HTTPException
from models.users import User, UserToken
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.users import UserRequest,UserUpdateRequest,UserChangePasswordRequest
from utils import security


# 根据用户名获取用户信息
async def get_user_by_username(db: AsyncSession, username: str):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()
    


# 创建新用户
async def create_user(db: AsyncSession, user_data: UserRequest):
    hashed_password = security.get_password_hash(user_data.password)
    user = User(username = user_data.username,password = hashed_password)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user



# 生成用户令牌
async def create_token(db: AsyncSession, user_id: int):
    token = str(uuid.uuid4())
    expires_at = datetime.now() + timedelta(days=7)
    query = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()
    if user_token:
        user_token.token = token
        user_token.expires_at = expires_at
        await db.commit()
    else:
        user_token = UserToken(user_id=user_id, token=token, expires_at=expires_at)
        db.add(user_token)
        await db.commit()
    return token



# 验证用户
async def authenticate_user(db: AsyncSession, username: str, password: str):
    user = await get_user_by_username(db,username=username)
    if not user:
        return None
    if not security.verify_password(password,hashed_password=user.password):
        return None
    
    return user



# 根据token查询用户
async def get_user_by_token(db: AsyncSession, token: str):
    query = select(UserToken).where(UserToken.token == token)
    result = await db.execute(query)
    db_token = result.scalar_one_or_none()

    if not db_token or db_token.expires_at < datetime.now():
        return None
    
    query = select(User).where(User.id == db_token.user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()



#更新用户信息
async def update_user(db: AsyncSession, username: str, user_data: UserUpdateRequest):
    query = update(User).where(User.username == username).values(**user_data.model_dump(
        exclude_unset=True,    
        exclude_none=True
    ))
    result = await db.execute(query)
    await db.commit()

    #检查更新
    if result.rowcount ==0:
        raise HTTPException(status_code=404,detail="用户不存在")

    # 返回更新后的用户信息
    return await get_user_by_username(db, username=username)



#更新用户密码
async def change_password(db:AsyncSession, user: User, old_password: str, new_password: str):
    if not security.verify_password(old_password,user.password):
        return False
    
    hashed_new_password = security.get_password_hash(new_password)
    user.password = hashed_new_password
    db.add(user)        #确保成功commit
    await db.commit()
    await db.refresh(user)
    return True