
from config.config import get_json_cache, set_cache_categrie
from typing import List,Any,Dict,Optional



CATEGORIES_KEY = "news:categories"
NEWS_LIST_PREFIX = "news_list:"


# 获取新闻分类缓存
async def get_cache_categries():
    return await get_json_cache(CATEGORIES_KEY)

# 写入新闻分类缓存
async def set_cache_categries(data: List[Dict[str, Any]],expire:int = 7200):
    return await set_cache_categrie(CATEGORIES_KEY, value=data, expire=expire)




# 写入新闻列表缓存
async def set_cache_news_list(
        category_id: Optional[int], size: int ,page: int, news_list: List[Dict[str, Any]], expire: int = 1800):
    
    category_part =  category_id if category_id is not None else "all"
    key = f"{NEWS_LIST_PREFIX}{category_part}:{page}:{size}"
    return await set_cache_categrie(key, value=news_list, expire=expire)


# 获取新闻列表缓存
async def get_cache_news_list(category_id: Optional[int], size: int ,page: int):
    category_part =  category_id if category_id is not None else "all"
    key = f"{NEWS_LIST_PREFIX}{category_part}:{page}:{size}"
    return await get_json_cache(key)