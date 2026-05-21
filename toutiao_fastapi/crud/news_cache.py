from fastapi.encoders import jsonable_encoder
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from models.news import Category, News
from schemas.base import NewsItemBase
from sqlalchemy import func
from cache.news_cache import get_cache_categries,set_cache_categries,get_cache_news_list,set_cache_news_list

# 获取新闻分类列表
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):

    cached_categories = await get_cache_categries()
    if cached_categories is not None:
        return cached_categories

    stmt = select(Category).offset(skip).limit(limit)
    result = await db.execute(stmt)
    categories = result.scalars().all()


    # 无论是否有数据，都进行转换
    categories = jsonable_encoder(categories)
    if categories:
        await set_cache_categries(categories)

    return categories


# 获取新闻列表
async def get_news_list(
    db: AsyncSession, category_id: int, skip: int = 0, limit: int = 10
):
    page = skip // limit + 1
    cache_list = await get_cache_news_list(category_id=category_id, size=limit, page=page)
    if cache_list:
        return [News(**item) for item in cache_list]

    stmt = select(News).where(News.category_id == category_id).offset(skip).limit(limit)
    result = await db.execute(stmt)
    news_list = result.scalars().all()


    if news_list:
        news_data = [NewsItemBase.model_validate(item).model_dump(mode="json",by_alias=False) for item in news_list]
        await set_cache_news_list(category_id=category_id, size=limit, page=page, news_list=news_data)

    return news_list


# 获取新闻数量
async def get_news_count(db: AsyncSession, category_id: int):
    stmt = select(func.count(News.id)).where(News.category_id == category_id)
    result = await db.execute(stmt)
    news_count = result.scalar_one()
    return news_count


# 获取新闻详情
async def get_news_detail(db: AsyncSession, news_id: int):
    stmt = select(News).where(News.id == news_id)
    result = await db.execute(stmt)
    news_detail = result.scalar_one_or_none()
    return news_detail


# 增加新闻浏览量
async def increase_news_views(db: AsyncSession, news_id: int):
    stmt = update(News).where(News.id == news_id).values(views=News.views + 1)
    result = await db.execute(stmt)
    await db.commit()

    # 检查数据库是否命中数据
    return result.rowcount > 0


# 获取推荐新闻
async def get_related_news(
    db: AsyncSession, news_id: int, category_id: int, limit: int = 5
):
    stmt = (
        select(News)
        .where(News.category_id == category_id, News.id != news_id)
        .order_by(News.views.desc(), News.publish_time.desc())
        .limit(limit)
    )
    result = await db.execute(stmt)
    related_news = result.scalars().all()
    # 列表推导式选取核心数据
    return [{
        "id": news.id,
        "title": news.title,
        "content": news.content,
        "image": news.image,
        "author": news.author,
        "categoryId": news.category_id,
        "views": news.views,
    } for news in related_news]
    # return related_news
