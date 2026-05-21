import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from models.news import Category, News
from models.users import User
from datetime import datetime

@pytest.mark.asyncio
async def test_check_favorite(client, override_get_db):
    """测试检查新闻收藏状态"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 测试检查收藏状态
    response = client.get(
        "/api/favorite/check?newsId=1",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "检查收藏状态成功"

@pytest.mark.asyncio
async def test_add_favorite(client, override_get_db):
    """测试添加收藏"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 测试添加收藏
    response = client.post(
        "/api/favorite/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "添加收藏成功"

@pytest.mark.asyncio
async def test_remove_favorite(client, override_get_db):
    """测试取消收藏"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 先添加收藏
    client.post(
        "/api/favorite/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 测试取消收藏
    response = client.delete(
        "/api/favorite/remove?newsId=1",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "删除收藏成功"

@pytest.mark.asyncio
async def test_get_favorite_list(client, override_get_db):
    """测试获取收藏列表"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 先添加收藏
    client.post(
        "/api/favorite/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 测试获取收藏列表
    response = client.get(
        "/api/favorite/list",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "获取收藏列表成功"

@pytest.mark.asyncio
async def test_clear_favorite(client, override_get_db):
    """测试清空收藏列表"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 先添加收藏
    client.post(
        "/api/favorite/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 测试清空收藏列表
    response = client.delete(
        "/api/favorite/clear",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert "清空了" in response.json()["message"]