# Q&A - FastAPI 入门笔记

## 路由与请求

### Q: FastAPI 是基于哪些库构建的现代 Python Web 框架？

FastAPI 是一个基于 Starlette 和 Pydantic 的现代 Python Web 框架。

### Q: 在 FastAPI 中如何定义路由并处理路径参数和查询参数？

使用装饰器定义路由，例如 @app.get("/items/{item_id}")，路径参数自动进行类型转换和验证，查询参数使用函数默认值定义，如 q: str = None。

### Q: 在 FastAPI 中如何使用 Pydantic 模型定义请求体？

从 pydantic 导入 BaseModel，创建继承 BaseModel 的类，例如 class Item(BaseModel): name: str; price: float; is_offer: bool = False，然后在路由函数中声明为参数即可自动解析和验证。

### Q: FastAPI 中响应模型参数 response_model 的作用是什么？

使用 response_model 参数控制返回数据的格式，可以过滤掉敏感字段，只返回模型定义的字段。例如 @app.get("/items/{item_id}", response_model=Item)。

### Q: FastAPI 中的依赖注入如何实现？

使用 from fastapi import Depends，定义依赖函数（如 get_db），在路由函数参数中使用 db = Depends(get_db) 注入。依赖可以嵌套、复用，并支持异步。
