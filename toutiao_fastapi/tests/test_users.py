import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession
from crud import users
from schemas.users import UserRequest

@pytest.mark.asyncio
async def test_register(client, override_get_db):
    """测试用户注册"""
    response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "注册成功"
    assert "token" in response.json()["data"]
    assert "userInfo" in response.json()["data"]

@pytest.mark.asyncio
async def test_login(client, override_get_db):
    """测试用户登录"""
    # 先注册用户
    client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    
    # 登录
    response = client.post(
        "/api/user/login",
        json={"username": "testuser", "password": "password123"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "登录成功"
    assert "token" in response.json()["data"]
    assert "userInfo" in response.json()["data"]

@pytest.mark.asyncio
async def test_get_user_info(client, override_get_db):
    """测试获取用户信息"""
    # 先注册并登录
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 获取用户信息
    response = client.get(
        "/api/user/info",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "获取用户信息成功"
    assert "data" in response.json()

@pytest.mark.asyncio
async def test_update_user_info(client, override_get_db):
    """测试更新用户信息"""
    # 先注册并登录
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 更新用户信息
    response = client.put(
        "/api/user/update",
        json={"nickname": "测试用户", "bio": "这是一个测试用户"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "更新用户信息成功"

@pytest.mark.asyncio
async def test_change_password(client, override_get_db):
    """测试修改密码"""
    # 先注册并登录
    register_response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    token = register_response.json()["data"]["token"]
    
    # 修改密码
    response = client.put(
        "/api/user/password",
        json={"old_password": "password123", "new_password": "newpassword123"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["code"] == 200
    assert response.json()["message"] == "修改密码成功"

@pytest.mark.asyncio
async def test_register_existing_user(client, override_get_db):
    """测试注册已存在的用户"""
    # 先注册用户
    client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    
    # 再次注册相同用户名
    response = client.post(
        "/api/user/register",
        json={"username": "testuser", "password": "password123"}
    )
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "用户已存在"

@pytest.mark.asyncio
async def test_login_invalid_credentials(client, override_get_db):
    """测试登录无效凭证"""
    # 尝试使用不存在的用户登录
    response = client.post(
        "/api/user/login",
        json={"username": "nonexistent", "password": "password123"}
    )
    assert response.status_code == 401
    assert response.json()["code"] == 401
    assert response.json()["message"] == "用户名或密码错误"