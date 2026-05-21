from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, delete, update
from models.news import Category, News
from sqlalchemy import func


# 获取新闻分类列表
async def get_categories(db: AsyncSession, skip: int = 0, limit: int = 100):
    stmt = select(Category).offset(skip).limit(limit)
    result = await db.execute(stmt)
    categories = result.scalars().all()
    return categories


# 获取新闻列表
async def get_news_list(
    db: AsyncSession, category_id: int, skip: int = 0, limit: int = 10
):
    stmt = select(News).where(News.category_id == category_id).offset(skip).limit(limit)
    result = await db.execute(stmt)
    news_list = result.scalars().all()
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


# 发布新闻
async def create_news(
    db: AsyncSession, 
    title: str, 
    content: str, 
    category_id: int, 
    description: str = None, 
    image: str = None, 
    author: str = None
):
    """
    发布新闻
    """
    news = News(
        title=title,
        content=content,
        category_id=category_id,
        description=description,
        image=image,
        author=author
    )
    db.add(news)
    await db.commit()
    await db.refresh(news)
    return news


# 删除新闻
async def delete_news(
    db: AsyncSession, 
    news_id: int
):
    """
    删除新闻
    """
    from utils.logger import get_logger
    logger = get_logger()
    
    logger.debug(f"Deleting news: news_id={news_id}")
    
    try:
        stmt = delete(News).where(News.id == news_id)
        result = await db.execute(stmt)
        await db.commit()
        
        if result.rowcount > 0:
            logger.info(f"Deleted news: news_id={news_id}")
        else:
            logger.warning(f"News not found: news_id={news_id}")
        
        return result.rowcount > 0
    except Exception as e:
        logger.error(f"Delete news error: {str(e)}")
        await db.rollback()
        return False


# 修改新闻
async def update_news(
    db: AsyncSession, 
    news_id: int, 
    title: str = None, 
    content: str = None, 
    category_id: int = None, 
    description: str = None, 
    image: str = None, 
    author: str = None
):
    """
    修改新闻
    """
    from utils.logger import get_logger
    logger = get_logger()
    
    content_preview = content[:50] + '...' if content else 'None'
    logger.debug(f"Updating news: news_id={news_id}, title={title}, content={content_preview}, category_id={category_id}")
    
    try:
        # 检查新闻是否存在
        news = await get_news_detail(db, news_id)
        if not news:
            logger.warning(f"News not found: news_id={news_id}")
            return None
        
        # 更新新闻字段
        update_data = {}
        if title is not None:
            update_data['title'] = title
        if content is not None:
            update_data['content'] = content
        if category_id is not None:
            update_data['category_id'] = category_id
        if description is not None:
            update_data['description'] = description
        if image is not None:
            update_data['image'] = image
        if author is not None:
            update_data['author'] = author
        
        # 如果没有需要更新的字段，直接返回
        if not update_data:
            logger.debug(f"No fields to update for news: news_id={news_id}")
            return news
        
        # 执行更新
        stmt = update(News).where(News.id == news_id).values(update_data)
        await db.execute(stmt)
        await db.commit()
        
        # 重新获取更新后的新闻
        updated_news = await get_news_detail(db, news_id)
        
        if updated_news:
            logger.info(f"Updated news: news_id={news_id}, title={updated_news.title}")
        else:
            logger.warning(f"Failed to get updated news: news_id={news_id}")
        
        return updated_news
    except Exception as e:
        logger.error(f"Update news error: {str(e)}")
        await db.rollback()
        return None


# 搜索新闻
async def search_news(
    db: AsyncSession, 
    keyword: str, 
    category_id: int = None, 
    skip: int = 0, 
    limit: int = 10
):
    """
    搜索新闻
    """
    from utils.logger import get_logger
    logger = get_logger()
    
    logger.debug(f"Searching news: keyword={keyword}, category_id={category_id}, skip={skip}, limit={limit}")
    
    try:
        # 构建查询
        stmt = select(News)
        
        # 添加搜索条件
        if keyword:
            stmt = stmt.where(
                News.title.ilike(f"%{keyword}%") | 
                News.description.ilike(f"%{keyword}%") | 
                News.content.ilike(f"%{keyword}%")
            )
        
        # 添加分类条件
        if category_id:
            stmt = stmt.where(News.category_id == category_id)
        
        # 添加分页
        stmt = stmt.offset(skip).limit(limit)
        
        # 执行查询
        result = await db.execute(stmt)
        news_list = result.scalars().all()
        
        # 获取总数
        count_stmt = select(func.count(News.id))
        if keyword:
            count_stmt = count_stmt.where(
                News.title.ilike(f"%{keyword}%") | 
                News.description.ilike(f"%{keyword}%") | 
                News.content.ilike(f"%{keyword}%")
            )
        if category_id:
            count_stmt = count_stmt.where(News.category_id == category_id)
        count_result = await db.execute(count_stmt)
        total = count_result.scalar_one()
        
        logger.info(f"Searched news: found {len(news_list)} items, total: {total}")
        
        return news_list, total
    except Exception as e:
        logger.error(f"Search news error: {str(e)}")
        return [], 0
