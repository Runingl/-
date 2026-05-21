from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from crud import users
from schemas.ai import AIChatRequest, AIChatResponse        
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.chat_history import BaseChatMessageHistory
from collections import defaultdict
from utils.logger import get_logger

# 初始化日志记录器
logger = get_logger()


class InMemoryChatMessageHistory(BaseChatMessageHistory):
    """内存级聊天消息历史"""
    
    def __init__(self):
        """初始化"""
        self.messages = []
    
    def add_user_message(self, message):
        """添加用户消息"""
        self.messages.append(HumanMessage(content=message))
    
    def add_ai_message(self, message):
        """添加AI消息"""
        self.messages.append(AIMessage(content=message))
    
    def clear(self):
        """清空消息"""
        self.messages = []


class AIService:
    """AI 服务类"""
    
    def __init__(self):
        """初始化 AI 服务"""
        # 从环境变量获取配置
        import os
        self.api_key = os.getenv("ALIYUN_API_KEY", "")
        self.api_base = os.getenv("ALIYUN_API_BASE", "https://ark.cn-beijing.volces.com/api/v3")
        self.model_name = os.getenv("ALIYUN_MODEL_NAME")
        
        # 初始化模型
        self.llm = ChatOpenAI(
            api_key=self.api_key,
            base_url=self.api_base,
            model=self.model_name,
            temperature=0.7
        )
        
        # 初始化内存级存储
        self.user_histories = defaultdict(InMemoryChatMessageHistory)
    
    def _get_message_history(self, user_id: str):
        """获取用户消息历史"""
        return self.user_histories[user_id]
    
    async def chat(self, user_id: str, message: str) -> str:
        """AI 聊天"""
        logger.debug(f"AI chat: user_id={user_id}, message={message}")
        
        try:
            # 获取用户消息历史
            message_history = self._get_message_history(user_id)
            
            # 构建消息列表
            messages = [SystemMessage(content="你是一个智能助手，能够回答用户的问题。")]
            messages.extend(message_history.messages)
            messages.append(HumanMessage(content=message))
            
            # 调用模型
            response = await self.llm.ainvoke(messages)
            
            # 保存对话到历史记录
            message_history.add_user_message(message)
            message_history.add_ai_message(response.content)
            
            return response.content
        except Exception as e:
            logger.error(f"AI chat error: {str(e)}")
            # 返回友好的错误消息，而不是抛出异常
            return "抱歉，AI 服务暂时不可用，请稍后再试。"

    
    async def get_chat_history(self, user_id: str) -> list:
        """获取聊天历史"""
        logger.debug(f"Get chat history: user_id={user_id}")
        
        try:
            message_history = self._get_message_history(user_id)
            return [{
                "type": "human" if isinstance(msg, HumanMessage) else "ai",
                "content": msg.content
            } for msg in message_history.messages]
        except Exception as e:
            logger.error(f"Get chat history error: {str(e)}")
            raise
    
    async def clear_chat_history(self, user_id: str):
        """清空聊天历史"""
        logger.debug(f"Clear chat history: user_id={user_id}")
        
        try:
            message_history = self._get_message_history(user_id)
            message_history.clear()
        except Exception as e:
            logger.error(f"Clear chat history error: {str(e)}")
            raise