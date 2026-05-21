
from typing import Optional, List

from pydantic import BaseModel, Field, ConfigDict


class NewsCreateRequest(BaseModel):
    """
    发布新闻请求
    """
    title: str = Field(..., description="新闻标题", max_length=255)
    description: Optional[str] = Field(None, description="新闻描述", max_length=500)
    content: str = Field(..., description="新闻内容")
    image: Optional[str] = Field(None, description="封面图片URL", max_length=255)
    author: Optional[str] = Field(None, description="作者", max_length=100)
    category_id: int = Field(..., description="分类ID", alias="categoryId")

    model_config = ConfigDict(
        populate_by_name=True
    )


class NewsCreateResponse(BaseModel):
    """
    发布新闻响应
    """
    id: int
    title: str
    category_id: int = Field(alias="categoryId")
    publish_time: str = Field(alias="publishTime")

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )


class NewsDeleteRequest(BaseModel):
    """
    删除新闻请求
    """
    news_id: int = Field(..., description="新闻ID", alias="newsId")

    model_config = ConfigDict(
        populate_by_name=True
    )


class NewsDeleteResponse(BaseModel):
    """
    删除新闻响应
    """
    success: bool
    message: str

    model_config = ConfigDict(
        from_attributes=True
    )


class NewsUpdateRequest(BaseModel):
    """
    修改新闻请求
    """
    news_id: int = Field(..., description="新闻ID", alias="newsId")
    title: Optional[str] = Field(None, description="新闻标题", max_length=255)
    description: Optional[str] = Field(None, description="新闻描述", max_length=500)
    content: Optional[str] = Field(None, description="新闻内容")
    image: Optional[str] = Field(None, description="封面图片URL", max_length=255)
    author: Optional[str] = Field(None, description="作者", max_length=100)
    category_id: Optional[int] = Field(None, description="分类ID", alias="categoryId")

    model_config = ConfigDict(
        populate_by_name=True
    )


class NewsUpdateResponse(BaseModel):
    """
    修改新闻响应
    """
    id: int
    title: str
    category_id: int = Field(alias="categoryId")
    publish_time: str = Field(alias="publishTime")

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )


class NewsSearchRequest(BaseModel):
    """
    搜索新闻请求
    """
    keyword: str = Field(..., description="搜索关键词")
    category_id: Optional[int] = Field(None, description="分类ID", alias="categoryId")
    page: int = Field(1, description="页码", ge=1)
    page_size: int = Field(10, description="每页数量", ge=1, le=100, alias="pageSize")

    model_config = ConfigDict(
        populate_by_name=True
    )


class NewsSearchResponse(BaseModel):
    """
    搜索新闻响应
    """
    list: List[dict]
    total: int
    has_more: bool

    model_config = ConfigDict(
        from_attributes=True
    )
