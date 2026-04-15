from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 创建 API
app = FastAPI()

# 允许跨域（必须加，否则 RapidAPI 无法调用）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 首页接口（用来上架 RapidAPI）
@app.get("/")
def index():
    return {
        "code": 200,
        "msg": "success",
        "token": "sk_your_token_123456789",  # 你要卖的 Token
        "deploy": "Vercel 部署成功",
        "author": "my-api"
    }

# 测试接口
@app.get("/test")
def test():
    return {"status": "ok"}

# 健康检查（Vercel 专用，保证稳定运行）
@app.get("/health")
def health():
    return {"status": "running"}