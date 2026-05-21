import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from models.news import Category, News
from datetime import datetime

@pytest.mark.asyncio
async def test_add_history(client, override_get_db):
    """测试添加历史记录"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 测试添加历史记录
    response = client.post(
        "/api/history/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "添加成功"

@pytest.mark.asyncio
async def test_get_history_list(client, override_get_db):
    """测试获取历史记录列表"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 先添加历史记录
    client.post(
        "/api/history/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 测试获取历史记录列表
    response = client.get(
        "/api/history/list",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200

@pytest.mark.asyncio
async def test_clear_history(client, override_get_db):
    """测试清空历史记录"""
    # 先注册用户获取token
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 先添加历史记录
    client.post(
        "/api/history/add",
        json={"newsId": 1},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 测试清空历史记录
    response = client.delete(
        "/api/history/clear",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "清空成功"