from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from config.config import get_db
from models.users import User
from utils.auth import get_current_user
from utils.response import success_response
from schemas.ai import AIChatRequest, AIChatResponse
from services.ai_service import AIService
from utils.logger import get_logger

# 初始化日志记录器
logger = get_logger()

router = APIRouter(prefix="/api/ai", tags=["ai"])

# 初始化 AI 服务
ai_service = AIService()


# AI 聊天接口
@router.post("/chat", response_model=AIChatResponse)
async def chat(
    request: AIChatRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """AI 聊天接口"""
    logger.debug(f"AI chat request from user: {user.id}, message: {request.message}")
    
    try:
        response = await ai_service.chat(
            user_id=str(user.id),
            message=request.message
        )
        
        logger.info(f"AI chat response for user: {user.id}")
        return success_response(
            message="AI 聊天成功",
            data=AIChatResponse(response=response)
        )
    except Exception as e:
        logger.error(f"AI chat error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="AI 聊天失败"
        )


# 获取聊天历史
@router.get("/history")
async def get_chat_history(
    user: User = Depends(get_current_user)
):
    """获取聊天历史"""
    logger.debug(f"Get chat history for user: {user.id}")
    
    try:
        history = await ai_service.get_chat_history(user_id=str(user.id))
        
        logger.info(f"Retrieved chat history for user: {user.id}")
        return success_response(
            message="获取聊天历史成功",
            data={"history": history}
        )
    except Exception as e:
        logger.error(f"Get chat history error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="获取聊天历史失败"
        )


# 清空聊天历史
@router.delete("/history")
async def clear_chat_history(
    user: User = Depends(get_current_user)
):
    """清空聊天历史"""
    logger.debug(f"Clear chat history for user: {user.id}")
    
    try:
        await ai_service.clear_chat_history(user_id=str(user.id))
        
        logger.info(f"Cleared chat history for user: {user.id}")
        return success_response(
            message="清空聊天历史成功"
        )
    except Exception as e:
        logger.error(f"Clear chat history error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="清空聊天历史失败"
        )