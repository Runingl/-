from fastapi import APIRouter, Depends, Query, HTTPException
from typing import Optional
from crud import news
from config.config import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from crud import news_cache
from utils.logger import get_logger
from schemas.news import NewsCreateRequest, NewsDeleteRequest, NewsUpdateRequest

# 初始化日志记录器
logger = get_logger()

router = APIRouter(prefix="/api/news", tags=["news"])


# 获取新闻分类列表
@router.get("/categories")
async def get_categories(
    skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
):
    logger.debug(f"Getting categories: skip={skip}, limit={limit}")
    categories = await news_cache.get_categories(db, skip=skip, limit=limit)
    logger.info(f"Retrieved {len(categories)} categories")
    return {"code": 200, "message": "获取新闻分类成功", "data": categories}

# 获取新闻列表
@router.get("/list")
async def get_news_list(
    category_id: int = Query(..., alias="categoryId"),
    page: int = 1,
    page_size: int = Query(10, alias="pageSize", le=100),
    db: AsyncSession = Depends(get_db)
):
    logger.debug(f"Getting news list: category_id={category_id}, page={page}, page_size={page_size}")
    offset = (page - 1) * page_size
    news_list = await news_cache.get_news_list(db, category_id=category_id, skip=offset,limit=page_size)
    total = await news.get_news_count(db, category_id=category_id)
    has_more = (len(news_list) + offset) < total
    logger.info(f"Retrieved {len(news_list)} news items for category {category_id}, total: {total}")
    return {
        "code": 200,
        "message": "获取新闻列表成功",
        "data": {
            "list": news_list,
            "total": total,
            "hasMore": has_more
        }
    }



#获取新闻详情
@router.get("/detail")
async def get_news_detail(
    news_id: int = Query(..., alias="id"),
    db: AsyncSession = Depends(get_db)
):
    logger.debug(f"Getting news detail: news_id={news_id}")
    news_detail = await news.get_news_detail(db, news_id=news_id)
    if not news_detail:
        logger.warning(f"News not found: news_id={news_id}")
        raise HTTPException(status_code=404, detail="新闻未找到")
        
    views_res = await news.increase_news_views(db, news_detail.id)
    if not views_res:
        logger.warning(f"Failed to increase views: news_id={news_id}")
        raise HTTPException(status_code=404, detail="新闻未找到")

    related_news = await news.get_related_news(db, category_id=news_detail.category_id, news_id=news_detail.id)
    if not related_news:
        logger.warning(f"Related news not found: news_id={news_id}, category_id={news_detail.category_id}")
        related_news = []

    logger.info(f"Retrieved news detail: news_id={news_id}, title={news_detail.title}")
    return{
        "code": 200,
        "message": "获取新闻详情成功",
        "data": {
            "id": news_detail.id,
            "title": news_detail.title,
            "description": news_detail.description,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "categoryId": news_detail.category_id,
            "views": news_detail.views,
            "publishTime": news_detail.publish_time,
            "relatedNews": related_news
        }
    }


# 发布新闻
@router.post("/create")
async def create_news(
    news_data: NewsCreateRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    发布新闻
    """
    logger.debug(f"Creating news: title={news_data.title}, category_id={news_data.category_id}")
    
    # 验证分类是否存在
    category = await news.get_categories(db, skip=0, limit=100)
    category_ids = [cat.id for cat in category]
    if news_data.category_id not in category_ids:
        logger.warning(f"Category not found: category_id={news_data.category_id}")
        raise HTTPException(status_code=404, detail="分类不存在")
    
    # 创建新闻
    created_news = await news.create_news(
        db,
        title=news_data.title,
        content=news_data.content,
        category_id=news_data.category_id,
        description=news_data.description,
        image=news_data.image,
        author=news_data.author
    )
    
    logger.info(f"Created news: id={created_news.id}, title={created_news.title}")
    
    return {
        "code": 200,
        "message": "发布新闻成功",
        "data": {
            "id": created_news.id,
            "title": created_news.title,
            "categoryId": created_news.category_id,
            "publishTime": created_news.publish_time
        }
    }


# 删除新闻
@router.delete("/delete")
async def delete_news(
    news_data: NewsDeleteRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    删除新闻
    """
    logger.debug(f"Deleting news: news_id={news_data.news_id}")
    
    # 检查新闻是否存在
    news_item = await news.get_news_detail(db, news_data.news_id)
    if not news_item:
        logger.warning(f"News not found: news_id={news_data.news_id}")
        raise HTTPException(status_code=404, detail="新闻未找到")
    
    # 删除新闻
    deleted = await news.delete_news(db, news_data.news_id)
    if not deleted:
        logger.warning(f"Failed to delete news: news_id={news_data.news_id}")
        raise HTTPException(status_code=500, detail="删除新闻失败")
    
    logger.info(f"Deleted news: news_id={news_data.news_id}, title={news_item.title}")
    
    return {
        "code": 200,
        "message": "删除新闻成功",
        "data": {
            "success": True,
            "message": "新闻删除成功"
        }
    }


# 修改新闻
@router.put("/update")
async def update_news(
    news_data: NewsUpdateRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    修改新闻
    """
    logger.debug(f"Updating news: news_id={news_data.news_id}")
    
    # 检查新闻是否存在
    news_item = await news.get_news_detail(db, news_data.news_id)
    if not news_item:
        logger.warning(f"News not found: news_id={news_data.news_id}")
        raise HTTPException(status_code=404, detail="新闻未找到")
    
    # 验证分类是否存在
    if news_data.category_id is not None:
        category = await news.get_categories(db, skip=0, limit=100)
        category_ids = [cat.id for cat in category]
        if news_data.category_id not in category_ids:
            logger.warning(f"Category not found: category_id={news_data.category_id}")
            raise HTTPException(status_code=404, detail="分类不存在")
    
    # 修改新闻
    updated_news = await news.update_news(
        db,
        news_id=news_data.news_id,
        title=news_data.title,
        content=news_data.content,
        category_id=news_data.category_id,
        description=news_data.description,
        image=news_data.image,
        author=news_data.author
    )
    
    if not updated_news:
        logger.warning(f"Failed to update news: news_id={news_data.news_id}")
        raise HTTPException(status_code=500, detail="修改新闻失败")
    
    logger.info(f"Updated news: news_id={news_data.news_id}, title={updated_news.title}")
    
    return {
        "code": 200,
        "message": "修改新闻成功",
        "data": {
            "id": updated_news.id,
            "title": updated_news.title,
            "categoryId": updated_news.category_id,
            "publishTime": updated_news.publish_time
        }
    }


# 搜索新闻
@router.get("/search")
async def search_news(
    keyword: str = Query(..., description="搜索关键词"),
    category_id: Optional[int] = Query(None, description="分类ID", alias="categoryId"),
    page: int = Query(1, description="页码", ge=1),
    page_size: int = Query(10, description="每页数量", ge=1, le=100, alias="pageSize"),
    db: AsyncSession = Depends(get_db)
):
    """
    搜索新闻
    """
    logger.debug(f"Searching news: keyword={keyword}, category_id={category_id}, page={page}, page_size={page_size}")
    
    # 计算偏移量
    offset = (page - 1) * page_size
    
    # 搜索新闻
    news_list, total = await news.search_news(
        db,
        keyword=keyword,
        category_id=category_id,
        skip=offset,
        limit=page_size
    )
    
    # 构建响应数据
    news_data = [{
        "id": news.id,
        "title": news.title,
        "description": news.description,
        "image": news.image,
        "author": news.author,
        "categoryId": news.category_id,
        "views": news.views,
        "publishTime": news.publish_time
    } for news in news_list]
    
    # 计算是否有更多数据
    has_more = (len(news_list) + offset) < total
    
    logger.info(f"Searched news: found {len(news_list)} items, total: {total}")
    
    return {
        "code": 200,
        "message": "搜索新闻成功",
        "data": {
            "list": news_data,
            "total": total,
            "hasMore": has_more
        }
    }


# 获取用户发布的新闻列表（兼容前端调用）
@router.get("/user")
async def get_user_news(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100, alias="pageSize"),
    db: AsyncSession = Depends(get_db)
):
    """
    获取用户发布的新闻（当前无权限区分，返回空列表）
    """
    logger.debug(f"Getting user news list: page={page}, page_size={page_size}")
    
    # 由于移除了author_id权限区分，暂时返回空列表
    return {
        "code": 200,
        "message": "获取成功",
        "data": {
            "list": [],
            "total": 0,
            "hasMore": False
        }
    }

