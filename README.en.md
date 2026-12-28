# FastAPI Request and Response Examples

[简体中文](README.md) · **English**

Learn path parameters, query strings, body validation, redirects and response filtering in a single Python module.

## Quick start

Use Python 3.10+ and Pydantic 2. The install command includes the email validator required by EmailStr.

```sh
python -m pip install fastapi uvicorn "pydantic>=2" email-validator
python -m uvicorn main:app --host 127.0.0.1
```

Open http://127.0.0.1:8000/items/7?skip=2&limit=5. Replace 7 with a letter and compare the normal response with the 422 validation error.

## Request and response

```http
GET /items/7?skip=2&limit=5
```

```json
{"item_id":7,"skip":2,"limit":5}
```

## Usage notes

Try `POST /users/` with fictional data in /docs and check that the response omits the password. Some endpoints echo request information. Keep the exercise local.

## Files and resources

[main.py](main.py)
