from fastapi import FastAPI,Header, Cookie
from pydantic import BaseModel,EmailStr
from fastapi.responses import RedirectResponse #重定向
from fastapi.responses import JSONResponse
app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

#查询参数 + 2个查询参数
@app.get("/items/{item_id}")
def read_item(item_id: int, skip: int = 0, limit: int = 10):
    return {"item_id": item_id, "skip": skip, "limit": limit}

#请求体
class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

@app.post("/items2/")
def create_item(item: Item):
    return item

@app.get("/itemsheader/")
def read_item(user_agent: str = Header(None), session_token: str = Cookie(None)):
    return {"User-Agent": user_agent, "Session-Token": session_token}


@app.get("/redirect")
def redirect():
    return RedirectResponse(url="/itemsheader/")

#自定义响应头
@app.get("/items3/{item_id}")
def read_item(item_id: int):
    content = {"item_id": item_id}
    headers = {"X-Custom-Header": "custom-header-value"}
    return JSONResponse(content=content, headers=headers)

#pydantic 自动校验器
#如果是字符串写错类型：Input should be a valid string
#JSON decode error
class Item(BaseModel):
    name: str               # 必填：商品名称
    description: str | None = None  # 可选：商品描述
    price: float            # 必填：商品价格
    tax: float | None = None        # 可选：税费

@app.post("/items/")
async def create_item(item: Item):
    # 访问模型属性
    print(item.name)       # 直接访问属性
    print(item.price)      # 编辑器提供自动补全

    # 序列化为字典
    item_dict = item.model_dump()
    print(item_dict)       # {"name": "Foo", "description": None, "price": 45.2, "tax": None}

    # 序列化为 JSON 字符串
    item_json = item.model_dump_json()
    print(item_json)       # '{"name":"Foo","description":null,"price":45.2,"tax":null}'

    return item_dict,item_json

# pydantic模型继承
class UserBase(BaseModel):
    username: str       # 必填
    email: EmailStr     # 必填，自动校验邮箱格式
    full_name: str | None = None  # 可选


# 创建用户时的输入模型（包含密码）
class UserCreate(UserBase):
    password: str       # 必填


# 返回用户信息时的输出模型（不包含密码）
class UserOut(UserBase):
    id: int             # 由服务器生成


# 使用示例
@app.post("/users/", response_model=UserOut)
async def create_user(user: UserCreate):
    # 函数接收 UserCreate（含密码），但响应使用 UserOut（不含密码）
    # 这样密码就不会出现在 API 响应中
    return {"id": 1, **user.model_dump(exclude={"password"})}