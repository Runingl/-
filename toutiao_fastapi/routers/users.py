from fastapi import APIRouter, Depends, HTTPException, status, Header
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from config.config import get_db
from schemas.users import UserRequest, UserAuthResponse, UserInfoResponse, UserUpdateRequest, UserChangePasswordRequest
from crud import users
from utils.response import success_response
from utils.auth import get_current_user, get_current_user_optional
from models.users import User
from utils.logger import get_logger

# 初始化日志记录器
logger = get_logger()

router = APIRouter(
    prefix="/api/user",
    tags=["users"]
)


# 用户注册
@router.post("/register")
async def register(
    user_data: UserRequest,
    db: AsyncSession = Depends(get_db),
    
):
    logger.debug(f"Registering user: username={user_data.username}")
    existing_user = await users.get_user_by_username(db, username=user_data.username)
    if existing_user:
        logger.warning(f"User already exists: username={user_data.username}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户已存在")
    user = await users.create_user(db, user_data=user_data)
    token = await users.create_token(db, user_id=user.id)
    logger.info(f"User registered successfully: username={user_data.username}, user_id={user.id}")

    response_data = UserAuthResponse(token=token, user_info=UserInfoResponse.model_validate(user)  )
    return success_response(message="注册成功", data=response_data)



#用户登录
@router.post("/login")
async def login(user_data: UserRequest, db: AsyncSession = Depends(get_db)):
    logger.debug(f"User login attempt: username={user_data.username}")
    user = await users.authenticate_user(db, username=user_data.username, password=user_data.password)
    if not user:
        logger.warning(f"Login failed: username={user_data.username}")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="用户名或密码错误")
    token = await users.create_token(db, user_id=user.id)
    logger.info(f"User logged in successfully: username={user_data.username}, user_id={user.id}")
    response_data = UserAuthResponse(token=token, user_info=UserInfoResponse.model_validate(user))

    return success_response(data=response_data, message="登录成功")



#获取用户详细信息
@router.get("/info")
async def get_user_info(user: User = Depends(get_current_user)):
    logger.debug(f"Getting user info: user_id={user.id}, username={user.username}")
    logger.info(f"Retrieved user info: user_id={user.id}, username={user.username}")
    return success_response(data=UserInfoResponse.model_validate(user), message="获取用户信息成功")


# 获取当前用户信息（兼容前端调用路径，支持未登录状态）
@router.get("/current")
async def get_current_user_info(user: Optional[User] = Depends(get_current_user_optional)):
    if not user:
        logger.debug("Getting current user info: not logged in or token expired")
        return {
            "code": 401,
            "message": "未登录或token已过期",
            "data": None
        }
    
    logger.debug(f"Getting current user info: user_id={user.id}, username={user.username}")
    logger.info(f"Retrieved current user info: user_id={user.id}, username={user.username}")
    return success_response(data=UserInfoResponse.model_validate(user), message="获取用户信息成功")


#测试获取用户详细信息
# @router.get("/info/test")
# async def get_user_info(db: AsyncSession = Depends(get_db), token: str = Header(...)):

#     user = await users.get_user_by_token(db, token=token)
#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="无效的令牌或已经过期"
#         )

#     return success_response(
#         data=UserInfoResponse.model_validate(user),
#         message="测试获取用户信息成功"
#     )



#更新用户信息
@router.put("/update")
async def update_user_info(
    user_data: UserUpdateRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    await users.update_user(db, username=user.username, user_data=user_data)
    return success_response(data=UserInfoResponse.model_validate(user),message="更新用户信息成功")


# @router.put("/update/test"
# async def update_user_info_test(
#     username: str, 
#     user_data: UserUpdateRequest,
#     db: AsyncSession = Depends(get_db)
# ):
#     # 直接调用更新逻辑
#     updated_user = await users.update_user(db, username=username, user_data=user_data)

#     return success_response(
#         data=UserInfoResponse.model_validate(updated_user),
#         message="测试更新成功"
#     )


#修改密码
@router.put("/password")
async def update_password(
    password_data: UserChangePasswordRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await users.change_password(db, user=user, old_password=password_data.old_password, new_password=password_data.new_password)
    if not result:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="修改密码失败，请稍后再试")
    return success_response(message="修改密码成功")
    

# @router.put("/password/test", summary="修改密码（测试接口，直接填用户名）")
# async def update_password_test(
#     username: str,  # 测试时直接填要修改的用户名
#     password_data: UserChangePasswordRequest,
#     db: AsyncSession = Depends(get_db)
# ):
#     # 1. 先根据用户名查到用户
#     user = await users.get_user_by_username(db, username=username)
#     if not user:
#         raise HTTPException(status_code=404, detail="用户不存在")

#     # 2. 执行修改密码逻辑（和正式接口完全一样）
#     result = await users.change_password(
#         db,
#         user=user,
#         old_password=password_data.old_password,
#         new_password=password_data.new_password
#     )

#     if not result:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="测试修改密码失败"
#         )

#     return success_response(message="测试：密码修改成功")