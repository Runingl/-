from pydantic import BaseModel, Field


class AIChatRequest(BaseModel):
    """AI 聊天请求"""
    message: str = Field(..., description="聊天消息")


class AIChatResponse(BaseModel):
    """AI 聊天响应"""
    response: str = Field(..., description="AI 回复")