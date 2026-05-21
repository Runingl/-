from fastapi import APIRouter, Query, Depends, HTTPException, status
from typing import Optional
from config.config import get_db
from models.users import User
from routers import news
from utils.auth import get_current_user, get_current_user_optional
from utils.response import success_response

from sqlalchemy.ext.asyncio import AsyncSession
from crud import favorite
from schemas.favorite import (
    FavoriteCheckResponse,
    FavoriteAddRequest,
    FavoriteListResponse,
)
from utils.logger import get_logger

# 初始化日志记录器
logger = get_logger()

router = APIRouter(prefix="/api/favorite", tags=["favorite"])


# 检查新闻收藏（登录可选，未登录静默返回未收藏）
@router.get("/check")
async def check_favorite(
    news_id: int = Query(..., alias="newsId"),
    user: Optional[User] = Depends(get_current_user_optional),
    db: AsyncSession = Depends(get_db),
):
    if not user:
        logger.debug(f"Checking favorite status: not logged in, news_id={news_id}")
        return success_response(
            data=FavoriteCheckResponse(isFavorite=False), message="检查收藏状态成功"
        )
    
    logger.debug(f"Checking favorite status: user_id={user.id}, news_id={news_id}")
    is_favorited = await favorite.is_news_favorite(
        db, user_id=user.id, news_id=news_id
    )
    logger.info(f"Checked favorite status: user_id={user.id}, news_id={news_id}, is_favorited={is_favorited}")
    return success_response(
        data=FavoriteCheckResponse(isFavorite=is_favorited), message="检查收藏状态成功"
    )


# 添加收藏
@router.post("/add")
async def add_favorite(
    data: FavoriteAddRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    logger.debug(f"Adding favorite: user_id={user.id}, news_id={data.news_id}")
    result = await favorite.add_news_favorite(db, user_id=user.id, news_id=data.news_id)
    logger.info(f"Added favorite: user_id={user.id}, news_id={data.news_id}")
    return success_response(message="添加收藏成功", data=result)


# 取消收藏
@router.delete("/remove")
async def remove_favorite(
    news_id: int = Query(..., alias="newsId"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    logger.debug(f"Removing favorite: user_id={user.id}, news_id={news_id}")
    result = await favorite.remove_news_favorite(db, user_id=user.id, news_id=news_id)
    if not result:
        logger.warning(f"Favorite not found: user_id={user.id}, news_id={news_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="收藏记录不存在"
        )
    logger.info(f"Removed favorite: user_id={user.id}, news_id={news_id}")
    return success_response(message="删除收藏成功")


# 获取收藏列表（登录可选，未登录返回空列表）
@router.get("/list")
async def get_favorite_list(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100, alias="pageSize"),
    user: Optional[User] = Depends(get_current_user_optional),
    db: AsyncSession = Depends(get_db),
):
    if not user:
        logger.debug(f"Getting favorite list: not logged in")
        data = FavoriteListResponse(list=[], total=0, hasMore=False)
        return success_response(message="获取收藏列表成功", data=data)
    
    logger.debug(f"Getting favorite list: user_id={user.id}, page={page}, page_size={page_size}")
    rows, total = await favorite.get_favorite_list(
        db, user_id=user.id, page=page, page_size=page_size
    )
    favorite_list = [
        {
            "id": news.id,
            "title": news.title,
            "description": news.description,
            "content": news.content,
            "image": news.image,
            "author": news.author,
            "categoryId": news.category_id,
            "views": news.views,
            "publishTime": news.publish_time,
            "favorite_time": int(favorite_time.timestamp()),
            "favorite_id": favorite_id
        }
        for news, favorite_time, favorite_id in rows
    ]
    has_more = total > page * page_size
    logger.info(f"Retrieved {len(favorite_list)} favorites for user {user.id}, total: {total}")
    data = FavoriteListResponse(list=favorite_list, total=total, hasMore=has_more)
    return success_response(message="获取收藏列表成功", data=data)



# 清空收藏列表
@router.delete("/clear")
async def clear_favorite(
    user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)
):
    logger.debug(f"Clearing favorites: user_id={user.id}")
    count = await favorite.remove_all_favorites(db, user_id=user.id)
    logger.info(f"Cleared {count} favorites for user {user.id}")
    return success_response(message=f"清空了{count}了条记录")





