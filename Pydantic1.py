from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    model: str = "deepseek-chat"
    temperature: float = 0.7
    stream: bool = True


# request = ChatRequest(message="Hello")
#
# print(request) # message='Hello' model='deepseek-chat' temperature=0.7 stream=True
# print(request.model) # deepseek-chat

request = ChatRequest(message="Hello")
data = request.model_dump()
json_str = request.model_dump_json()
print(data)  # {'message': 'Hello', 'model': 'deepseek-chat', 'temperature': 0.7, 'stream': True}
print(type(data))  # <class 'dict'>

print(json_str) # {"message":"Hello","model":"deepseek-chat","temperature":0.7,"stream":true}
print(type(json_str)) # <class 'str'>

# ----------------------------------------
