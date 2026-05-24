# FastAPI 入门笔记

## 路由与请求

FastAPI 是一个基于 Starlette 和 Pydantic 的现代 Python Web 框架。

使用装饰器定义路由：
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

路径参数会自动进行类型转换和验证。查询参数使用函数默认值定义。

## 请求体与 Pydantic 模型

使用 Pydantic 模型定义请求体：
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = False

在路由函数中声明为参数即可自动解析和验证：
@app.post("/items/")
def create_item(item: Item):
    return item

## 响应模型

使用 response_model 参数控制返回数据的格式：
@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int):
    return get_item(item_id)

响应模型可以过滤掉敏感字段，只返回模型定义的字段。

## 依赖注入

FastAPI 支持依赖注入，用于共享逻辑：
from fastapi import Depends

def get_db():
    db = connect_to_db()
    yield db
    db.close()

@app.get("/users/")
def read_users(db = Depends(get_db)):
    return db.query(User).all()

依赖可以嵌套、复用，支持异步。
