from pydantic import BaseModel, ConfigDict, ValidationError


# class ChatRequest(BaseModel):
#     model_config = ConfigDict(extra="forbid")  # extra='forbid'：禁止多余字段
#
#     message: str
#     model: str = "deepseek-chat"
#
#
# try:
#     request = ChatRequest(
#         message="你好",
#         model="deepseek-chat",
#         unknown_field="xxx"
#     )
# except ValidationError as e:
#     print(e)

#----------------------
from pydantic import BaseModel, Field, ValidationError, field_validator

# field_validator：字段级校验
# class ChatRequest(BaseModel):
#     message: str = Field(..., min_length=1)
#
#     @field_validator("message")
#     @classmethod
#     def validate_message(cls, value: str) -> str:
#         if "广告" in value:
#             raise ValueError("message 不能包含广告内容")
#
#         return value
#
# try:
#     request = ChatRequest(message="这是一条广告")
# except ValidationError as e:
#     print(e)

#--------------------------------------------------------------
# from pydantic import BaseModel, field_validator
#
# #field_validator：规范化输入
# class UserCreateRequest(BaseModel):
#     email: str
#
#     @field_validator("email")
#     @classmethod
#     def normalize_email(cls, value: str) -> str:
#         return value.strip().lower()
#
#
# request = UserCreateRequest(email="  DAWEI@EXAMPLE.COM  ")
#
# print(request.email)  # dawei@example.com
# -------------------------------------------------------------------------------

# from pydantic import BaseModel, Field, ValidationError, model_validator
#
# # model_validator：模型级校验
# class ChatRequest(BaseModel):
#     message: str
#     stream: bool = True
#     callback_url: str | None = None
#
#     @model_validator(mode="after")
#     def validate_callback_url(self):
#         if self.stream is False and self.callback_url is None:
#             raise ValueError("非流式任务必须提供 callback_url")
#
#         return self
#
# try:
#     request = ChatRequest(
#         message="生成一份报告",
#         stream=False
#     )
# except ValidationError as e:
#     print(e)

#----------------------------------------------------------------

# from pydantic import BaseModel
#
# # 序列化：exclude_none
# class ChatResponse(BaseModel):
#     answer: str
#     session_id: str | None = None
#     trace_id: str | None = None
#
#
# response = ChatResponse(answer="你好，我是 AI 助手")
#
# print(response.model_dump()) # {'answer': '你好，我是 AI 助手', 'session_id': None, 'trace_id': None}
# print(response.model_dump(exclude_none=True))  # {'answer': '你好，我是 AI 助手'}
#---------------------------------------------------------------------------------

from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    email: str
    password: str


user = User(
    id=1,
    name="大伟",
    email="dawei@example.com",
    password="123456"
)

print(user.model_dump(exclude={"password"}))  # {'id': 1, 'name': '大伟', 'email': 'dawei@example.com'}
print(user.model_dump(include={"id", "name"})) # {'id': 1, 'name': '大伟'}