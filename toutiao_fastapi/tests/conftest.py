import pytest
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from main import app
from config.config import get_db

# 创建测试数据库引擎
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

@pytest.fixture
async def test_db():
    """创建测试数据库会话"""
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=True
    )
    
    # 创建表
    from models import Base
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # 创建会话
    async_session = sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False
    )
    
    async with async_session() as session:
        yield session
    
    # 清理表
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    
    await engine.dispose()

@pytest.fixture
def override_get_db():
    """覆盖依赖项"""
    # 创建内存数据库引擎
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=True
    )
    
    # 创建表
    from models import Base
    import asyncio
    
    async def create_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    
    asyncio.run(create_tables())
    
    # 创建会话
    async_session = sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False
    )
    
    async def _override_get_db():
        async with async_session() as session:
            yield session
    
    app.dependency_overrides[get_db] = _override_get_db
    yield
    
    # 清理表
    async def drop_tables():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
        await engine.dispose()
    
    asyncio.run(drop_tables())
    del app.dependency_overrides[get_db]

@pytest.fixture
def client():
    """创建测试客户端"""
    return TestClient(app)