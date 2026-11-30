# 先执行BaseException.__new__ 会把传给构造函数的全部位置参数存进self.args  调用super().__init__则会覆盖self.args
class MyException(Exception):
    title = "请求错误"
    def __init__(self, msg, *args, **kwargs):
        super().__init__( *args, **kwargs)
        self.msg = msg


try:
    raise MyException("xxx失败了")  # 触发异常
except MyException as e:
    print("MyException异常被触发了", e.msg, e.title)
    print(e, e.args)
    print(Exception.args)  # <attribute 'args' of 'BaseException' objects>
    print(MyException.args) # <attribute 'args' of 'BaseException' objects>
    print(BaseException.args)  # <attribute 'args' of 'BaseException' objects>
except Exception as e:  # as e的作用是将捕获到的异常对象赋值给变量e
    print("Exception", e)

# ----------------------------------------------------------
# try:
#     # 逻辑代码
# except Exception as e:
#     # try中的代码如果有异常，则此代码块中的代码会执行
# finally:
#     # try中的代码无论是否报错.finally中的代码都会执行，一般用于释放资源

# -----------------------------------------------
# 在try或except中即使定义了return,也会执行最后的finally块中的代码（遇到return,会在return返回结果之前先执行finally，再返回return结果）
# def func():
#     try:
#         name = "张三"
#         return name
#     except Exception as e:
#         pass
#     finally:
#         print(666)
# func()
# ------------------------------------------
# def func():
#     print(666)
#     return "成功"
#
# def run(handler):
#     try:
#         num = handler()
#         print(num)
#         return func()
#     except Exception as e:
#         return "错误"
#     finally:
#         print("END")
#
#     print("结束")
#
# res = run(lambda: 123)
# print(res)
# 先执行return中的函数再执行finally最后再返回return结果
# 123
# 666
# END
# 成功

# ----------------------------------------------
# try:
#     # 这里放置可能会引发异常的代码
#     # 例如，尝试除以零
#     result = 10 / 0
# except Exception as e:
#     # 如果上面的代码引发了异常，这里将捕获并处理它
#     print("异常: {}".format(e))  # 异常: division by zero
#--------------------------------------------------
# class ProviderError(Exception):
#     def __init__(
#         self,
#         message: str,
#         provider: str,
#         status_code: int | None = None,
#         raw_error: str | None = None,
#     ):
#         self.message = message
#         self.provider = provider
#         self.status_code = status_code
#         self.raw_error = raw_error
#
#
#         super().__init__(message)
#
# class MyError(ProviderError):
#     pass
#
#
# try:
#     s = 10/0
# except Exception as exc:
#     raise MyError(
#         message="大模型调用超时",
#         provider="DEEPSEEK"
#     ) from exc
