from fastapi import Header, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.config import get_db
from starlette import status
from crud import users
from typing import Optional

async def get_current_user(
        authorization: str = Header(..., alias="Authorization"),
        db: AsyncSession = Depends(get_db)
        ):
    token = authorization.replace("Bearer ", "")
    user = await users.get_user_by_token(db, token=token)
    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="无效的令牌或已经过期")
    
    return user


async def get_current_user_optional(
        authorization: Optional[str] = Header(None, alias="Authorization"),
        db: AsyncSession = Depends(get_db)
        ):
    if not authorization:
        return None
    
    try:
        token = authorization.replace("Bearer ", "")
        user = await users.get_user_by_token(db, token=token)
        return user
    except Exception:
        return None