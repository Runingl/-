import pytest


def test_ai_chat(client, override_get_db):
    """测试 AI 聊天接口"""
    # 注册用户
    register_response = client.post(
        "/api/user/register",
        json={
            "username": "test_ai_user",
            "password": "test123456",
            "email": "test_ai@example.com",
            "nickname": "测试AI用户"
        }
    )
    assert register_response.status_code == 200
    
    # 登录获取令牌
    login_response = client.post(
        "/api/user/login",
        json={
            "username": "test_ai_user",
            "password": "test123456"
        }
    )
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]
    
    # 发送聊天请求
    response = client.post(
        "/api/ai/chat",
        json={"message": "你好，你是谁？"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 检查响应状态码
    assert response.status_code == 200
    
    # 检查响应结构
    data = response.json()
    assert data["code"] == 200
    assert data["message"] == "AI 聊天成功"
    assert "data" in data
    assert "response" in data["data"]
    assert isinstance(data["data"]["response"], str)


def test_get_chat_history(client, override_get_db):
    """测试获取聊天历史接口"""
    # 注册用户
    register_response = client.post(
        "/api/user/register",
        json={
            "username": "test_ai_user2",
            "password": "test123456",
            "email": "test_ai2@example.com",
            "nickname": "测试AI用户2"
        }
    )
    assert register_response.status_code == 200
    
    # 登录获取令牌
    login_response = client.post(
        "/api/user/login",
        json={
            "username": "test_ai_user2",
            "password": "test123456"
        }
    )
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]
    
    # 先发送一条聊天消息
    client.post(
        "/api/ai/chat",
        json={"message": "你好，你是谁？"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 获取聊天历史
    response = client.get(
        "/api/ai/history",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 检查响应状态码
    assert response.status_code == 200
    
    # 检查响应结构
    data = response.json()
    assert data["code"] == 200
    assert data["message"] == "获取聊天历史成功"
    assert "data" in data
    assert "history" in data["data"]
    assert isinstance(data["data"]["history"], list)


def test_clear_chat_history(client, override_get_db):
    """测试清空聊天历史接口"""
    # 注册用户
    register_response = client.post(
        "/api/user/register",
        json={
            "username": "test_ai_user3",
            "password": "test123456",
            "email": "test_ai3@example.com",
            "nickname": "测试AI用户3"
        }
    )
    assert register_response.status_code == 200
    
    # 登录获取令牌
    login_response = client.post(
        "/api/user/login",
        json={
            "username": "test_ai_user3",
            "password": "test123456"
        }
    )
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]
    
    # 先发送一条聊天消息
    client.post(
        "/api/ai/chat",
        json={"message": "你好，你是谁？"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 清空聊天历史
    response = client.delete(
        "/api/ai/history",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # 检查响应状态码
    assert response.status_code == 200
    
    # 检查响应结构
    data = response.json()
    assert data["code"] == 200
    assert data["message"] == "清空聊天历史成功"
    
    # 再次获取聊天历史，应该为空
    history_response = client.get(
        "/api/ai/history",
        headers={"Authorization": f"Bearer {token}"}
    )
    history_data = history_response.json()
    assert len(history_data["data"]["history"]) == 0