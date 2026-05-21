import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import async_sessionmaker,create_async_engine,AsyncSession
import redis.asyncio as redis
import json
from typing import Any
load_dotenv()


DATABASE_URL = os.getenv("DATABASE_URL")
REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = os.getenv("REDIS_PORT")
REDIS_DB = os.getenv("REDIS_DB")


async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    pool_size = 10,
    max_overflow =20
)


AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)


#数据库依赖项
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            raise e
        finally:
            await session.close()



#redis连接对象
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True
)


async def get_cache(key: str):
    try:
        return await redis_client.get(key)
    except Exception as e:
        print(f"获取缓存失败：{e}")
        return None
    

async def get_json_cache(key: str):
    try:
        data = await redis_client.get(key)
        if data:
            return json.loads(data)
    except Exception as e:
        print(f"获取json 缓存缓存失败： {e}")
        return None
    

async def set_cache_categrie(key: str, value: Any, expire: int = 3600):
    try:
        if isinstance(value, (dict,list)):
            #转字符串缓存
            value = json.dumps(value, ensure_ascii=False) # 中文正常保存
        await redis_client.setex(key, expire, value)
        return True
    except Exception as e:
        print(f"设置缓存失败：{e}")
        return None

