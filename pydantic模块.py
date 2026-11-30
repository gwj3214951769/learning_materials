from pydantic import BaseModel, validator

# Pydantic 它会在运行时真正读取注解并强制校验
class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    # message: str
    # session_id: str | None = None
    message: list[Message]
    model: str = "gpt-3.5-turbo"


request = ChatRequest(
    message=[
        Message(role="system", content="You are a helpful assistant"),
        Message(role="user", content="what is capital of France")
    ],
    model="gpt-3.5-turbo"
)
print(request.model_dump())



# try:
#     request = ChatRequest(message=123)
# except Exception as e:
#     print(e.json())  # [{"type":"string_type","loc":["message"],"msg":"Input should be a valid string","input":123,"url":"https://errors.pydantic.dev/2.11/v/string_type"}]

# request = ChatRequest(message="Hellow")
# print(request.message)   # Hellow
# print(request.session_id) # None
# print(request.model_dump()) # {'message': 'Hellow', 'session_id': None}
