from fastapi import APIRouter, Depends, Query, HTTPException
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from config.config import get_db
from crud import history
from models.users import User
from schemas.history import HistoryAddRequest, HistoryNewsItemResponse, HistoryListResponse
from utils.auth import get_current_user, get_current_user_optional
from utils.response import success_response
from utils.logger import get_logger

# 初始化日志记录器
logger = get_logger()

router = APIRouter(prefix="/api/history", tags=["history"])


@router.post("/add")
async def add_history(data: HistoryAddRequest,
                      user: Optional[User] = Depends(get_current_user_optional),
                      db: AsyncSession = Depends(get_db)):
    """
    添加历史记录（登录可选，token过期静默处理）
    """
    if not user:
        logger.debug(f"Skipping history: user not logged in or token expired, news_id={data.news_id}")
        return success_response(message="添加成功", data=None)
    
    logger.debug(f"Adding history: user_id={user.id}, news_id={data.news_id}")
    result = await history.add_history(db, user.id, data.news_id)
    logger.info(f"Added history: user_id={user.id}, news_id={data.news_id}")
    return success_response(message="添加成功", data=result)


@router.get("/list")
async def get_history_list(page: int = Query(1, ge=1),
                           page_size: int = Query(10, ge=1, le=100, alias="pageSize"),
                           user: Optional[User] = Depends(get_current_user_optional),
                           db: AsyncSession = Depends(get_db)):
    """
    获取历史记录列表（登录可选，未登录返回空列表）
    """
    if not user:
        logger.debug(f"Getting history list: not logged in")
        data = HistoryListResponse(list=[], total=0, hasMore=False)
        return success_response(data=data)
    
    logger.debug(f"Getting history list: user_id={user.id}, page={page}, page_size={page_size}")
    rows, total = await history.get_history_list(db, user.id, page, page_size)

    has_more = total > page * page_size

    history_list = [HistoryNewsItemResponse.model_validate({
        "id": news.id,
        "title": news.title,
        "description": news.description,
        "content": news.content,
        "image": news.image,
        "author": news.author,
        "category_id": news.category_id,
        "views": news.views,
        "publish_time": news.publish_time,
        "view_time": view_time,
        "history_id": history_id
    }) for news, view_time, history_id in rows]

    logger.info(f"Retrieved {len(history_list)} history items for user {user.id}, total: {total}")
    data = HistoryListResponse(list=history_list, total=total, hasMore=has_more)

    return success_response(data=data)


@router.delete("/delete/{history_id}")
async def delete_history(history_id: int,
                         user: User = Depends(get_current_user),
                         db: AsyncSession = Depends(get_db)):
    """
    删除历史记录
    """
    logger.debug(f"Deleting history: user_id={user.id}, history_id={history_id}")
    result = await history.delete_history(db, user.id, history_id)
    if not result:
        logger.warning(f"History not found: user_id={user.id}, history_id={history_id}")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="历史记录不存在")
    logger.info(f"Deleted history: user_id={user.id}, history_id={history_id}")
    return success_response(message="删除成功")


@router.delete("/clear")
async def clear_history(user: User = Depends(get_current_user),
                        db: AsyncSession = Depends(get_db)):
    """
    清空历史记录
    """
    logger.debug(f"Clearing history: user_id={user.id}")
    result = await history.clear_history(db, user.id)
    logger.info(f"Cleared history for user {user.id}")
    return success_response(message="清空成功")