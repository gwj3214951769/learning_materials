
class Local(object):
    def __init__(self):
        # self.storage = {}  # 会调用自己的__setattr__方法 此时初始化未成功
        object.__setattr__(self, "storage", {})   # 直接调用object中的__setattr__完成上面的设置  避免递归调用

    def __setattr__(self, key, value):
        self.storage[key] = value    # storage初始化未成功 会调用自己的__getattr__方法

    def __getattr__(self, item):
        return self.storage.get(item)   # 访问初始化未成功的storage 会一直递归调用__getattr__

local = Local()
local.x1 = 123
print(local.x1)  # 123
print(local.storage)  # {'x1': 123}
print(local.__dict__)  # {'storage': {'x1': 123}}
