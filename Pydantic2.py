from pydantic import BaseModel, Field, ConfigDict


class ChatRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)  # populate_by_name=True	允许用字段名（message）传参，而不只是 alias（msg）
    message: str = Field(..., alias="msg", min_length=1, max_length=1000, description="The message to be sent.") # ...表示必填
    model: str = Field("deepseek-chat", description="The user id.")
    temperature: float = Field(0.7, ge=0, le=2, description="The temperature.")
    stream: bool = Field(True, description="Whether the chat is streaming.")


request = ChatRequest(
    message="Hello!",
    # msg="Hello!",   # alias使用别的名字
)

request1 = ChatRequest(
    msg="Hello!",   # alias使用别的名字
)

print(request.model_dump()) # {'message': 'Hello!', 'model': 'deepseek-chat', 'temperature': 0.7, 'stream': True}
print(request1.model_dump()) # {'message': 'Hello!', 'model': 'deepseek-chat', 'temperature': 0.7, 'stream': True}