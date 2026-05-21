from fastapi import FastAPI
from routers import news, users,favorite,history, ai
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from utils.exception_hendlers import register_exception_handlers
from utils.logger import get_logger

# 初始化日志记录器
logger = get_logger()

app = FastAPI()

# 记录应用启动信息
logger.info("Starting News App API")


#注册全局异常处理器
register_exception_handlers(app)
 


# 配置 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许的源，开发阶段可以设置为 ["*"]，生产环境应指定具体的域名
    allow_credentials=True,  # 允许携带凭证（如 cookies）
    allow_methods=["*"],  # 允许的 HTTP 方法，开发阶段可以设置为 ["*"]，生产环境应指定具体的方法
    allow_headers=["*"],  # 允许的 HTTP 头，开发阶段可以设置为 ["*"]，生产环境应指定具体的头
)

# 添加 UTF-8 编码中间件
class UTF8Middleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers["Content-Type"] = "application/json; charset=utf-8"
        return response

app.add_middleware(UTF8Middleware)






@app.get("/")
async def root():
    return {"message": "Hello World"}


# 注册路由
app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)
app.include_router(history.router)
app.include_router(ai.router)








if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)