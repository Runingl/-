from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

def success_response(data=None, message: str = "Success"):
    content = {
        "code": 200,
        "message": message,
        "data": data
    }
    # 将响应内容转换为 JSON 格式并返回
    return JSONResponse(content=jsonable_encoder(content))