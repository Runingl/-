import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from models import Base
from models.news import Category, News
from models.users import User
from config.config import DATABASE_URL


async def create_news_tables():
    """
    创建新闻相关的数据库表
    """
    engine = create_async_engine(DATABASE_URL, echo=True)
    
    async with engine.begin() as conn:
        # 禁用外键约束
        await conn.execute(text("SET FOREIGN_KEY_CHECKS=0"))
        
        # 先创建新闻分类表
        await conn.run_sync(Category.__table__.create)
        # 然后创建新闻表
        await conn.run_sync(News.__table__.create)
        # 创建用户表
        await conn.run_sync(User.__table__.create)
        # 创建用户令牌表
        from models.users import UserToken
        await conn.run_sync(UserToken.__table__.create)
        
        # 启用外键约束
        await conn.execute(text("SET FOREIGN_KEY_CHECKS=1"))
    
    await engine.dispose()
    print("新闻相关表创建完成！")


if __name__ == "__main__":
    asyncio.run(create_news_tables())
