from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.get("/")
async def home():
    return {"user_id": 1001}


@app.get("/shop")
async def shop():
    return {"shop": "商品信息"}

if __name__ == "__main__":
    # 使用 uvicorn "fastapi quickstart:app" --reload 终端运行
    uvicorn.run("fastapi quickstart:app", host="127.0.0.1", port=8000, reload=True)
