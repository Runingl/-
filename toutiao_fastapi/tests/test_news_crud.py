import asyncio
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from crud import news
from models.news import News
from config.config import DATABASE_URL


@pytest.fixture(scope="function")
def event_loop():
    """
    创建事件循环
    """
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def db_session():
    """
    创建数据库会话
    """
    engine = create_async_engine(DATABASE_URL, echo=True)
    async_session = async_sessionmaker(engine, expire_on_commit=False)
    
    async with async_session() as session:
        yield session
    
    await engine.dispose()


async def test_delete_news():
    """
    测试删除新闻
    """
    engine = create_async_engine(DATABASE_URL, echo=True)
    async_session = async_sessionmaker(engine, expire_on_commit=False)
    
    async with async_session() as session:
        # 创建一个测试新闻
        test_news = News(
            title="测试新闻",
            content="测试内容",
            category_id=1,
            description="测试描述",
            image="http://example.com/image.jpg",
            author="测试作者"
        )
        session.add(test_news)
        await session.commit()
        await session.refresh(test_news)
        
        # 测试正常删除新闻
        deleted = await news.delete_news(session, test_news.id)
        assert deleted is True
        
        # 测试删除不存在的新闻
        deleted = await news.delete_news(session, 999999)
        assert deleted is False
    
    await engine.dispose()


async def test_update_news():
    """
    测试修改新闻
    """
    engine = create_async_engine(DATABASE_URL, echo=True)
    async_session = async_sessionmaker(engine, expire_on_commit=False)
    
    async with async_session() as session:
        # 创建一个测试新闻
        test_news = News(
            title="测试新闻",
            content="测试内容",
            category_id=1,
            description="测试描述",
            image="http://example.com/image.jpg",
            author="测试作者"
        )
        session.add(test_news)
        await session.commit()
        await session.refresh(test_news)
        
        # 测试修改新闻
        updated_news = await news.update_news(
            session,
            news_id=test_news.id,
            title="更新后的新闻标题",
            content="更新后的新闻内容"
        )
        assert updated_news is not None
        assert updated_news.title == "更新后的新闻标题"
        assert updated_news.content == "更新后的新闻内容"
        
        # 测试修改不存在的新闻
        updated_news = await news.update_news(
            session,
            news_id=999999,
            title="更新后的新闻标题"
        )
        assert updated_news is None
    
    await engine.dispose()


async def test_search_news():
    """
    测试搜索新闻
    """
    engine = create_async_engine(DATABASE_URL, echo=True)
    async_session = async_sessionmaker(engine, expire_on_commit=False)
    
    async with async_session() as session:
        # 创建测试新闻
        test_news1 = News(
            title="测试新闻1",
            content="测试内容1",
            category_id=1,
            description="测试描述1",
            image="http://example.com/image1.jpg",
            author="测试作者1"
        )
        test_news2 = News(
            title="测试新闻2",
            content="测试内容2",
            category_id=2,
            description="测试描述2",
            image="http://example.com/image2.jpg",
            author="测试作者2"
        )
        session.add(test_news1)
        session.add(test_news2)
        await session.commit()
        
        # 测试搜索所有新闻
        news_list, total = await news.search_news(session, keyword="")
        assert len(news_list) >= 2
        assert total >= 2
        
        # 测试按关键词搜索
        news_list, total = await news.search_news(session, keyword="测试新闻1")
        assert len(news_list) >= 1
        assert total >= 1
        assert any(news.title == "测试新闻1" for news in news_list)
        
        # 测试按分类搜索
        news_list, total = await news.search_news(session, keyword="", category_id=1)
        assert len(news_list) >= 1
        assert total >= 1
        assert any(news.category_id == 1 for news in news_list)
    
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(test_delete_news())
    asyncio.run(test_update_news())
    asyncio.run(test_search_news())
