import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from models.news import Category, News
from datetime import datetime

@pytest.mark.asyncio
async def test_get_categories(client, override_get_db):
    """测试获取新闻分类列表"""
    # 测试获取分类列表
    response = client.get("/api/news/categories")
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "获取新闻分类成功"

@pytest.mark.asyncio
async def test_get_news_list(client, override_get_db):
    """测试获取新闻列表"""
    # 测试获取新闻列表
    response = client.get("/api/news/list?categoryId=1&page=1&pageSize=10")
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "获取新闻列表成功"

@pytest.mark.asyncio
async def test_get_news_detail_not_found(client, override_get_db):
    """测试获取不存在的新闻详情"""
    # 测试获取不存在的新闻详情
    response = client.get("/api/news/detail?id=999")
    assert response.status_code == 404
    assert response.json()["code"] == 404
    assert response.json()["message"] == "新闻未找到"