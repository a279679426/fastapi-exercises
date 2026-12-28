# FastAPI 接口练习

**简体中文** · [English](README.en.md) · [项目详情](https://a279679426.github.io/fastapi-exercises.html)

## FastAPI 路径参数传字母为什么返回 422？

在一个 Python 文件里练习路径参数、查询参数、请求体校验、重定向和响应模型。

路径参数声明为整数时，字母无法转换，FastAPI 会在调用处理函数之前返回 422。检查响应中 loc 指向的具体字段。

## 快速开始

使用 Python 3.10+ 和 Pydantic 2。EmailStr 需要 email-validator，下面一并安装。

```sh
python -m pip install fastapi uvicorn "pydantic>=2" email-validator
python -m uvicorn main:app --host 127.0.0.1
```

打开 http://127.0.0.1:8000/items/7?skip=2&limit=5。将 7 换成字母，比较成功响应与 422 校验错误。

## 请求与响应

```http
GET /items/7?skip=2&limit=5
```

```json
{"item_id":7,"skip":2,"limit":5}
```

## 使用说明

在 /docs 中使用虚构数据测试 `POST /users/`，检查返回模型是否去掉密码字段。示例接口会回显部分请求信息，仅在本机练习。

## 相关文件

[main.py](main.py)
