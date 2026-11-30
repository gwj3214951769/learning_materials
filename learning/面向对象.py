# 定义类
# class MessageInfo:
#     # 方法
#     def send_email(self, to, body):
#         msg = f"给{to}发送邮件，内容:{body}"
#         print(msg)·
# # 创建对象
# obj = MessageInfo()
# # 调用方法
# obj.send_email("wupeiqi@live.com", "下班了")
# obj.send_email("xxxxx@live.com", "放假了")

# ------------------------------
# 定义类
# class MessageInfo:
#     # 方法
#     def send_email(self, to, body):
#         msg = f"给{to}发送邮件，内容:{body}"
#         print(msg)
#     # 方法
#     def send_dingding(self, to, body):
#         msg = f"给{to}发送钉钉，内容:{body}"
#         print(msg)
#     # 方法
#     def send_wechat(self, to, body):
#         msg = f"给{to}发送微信，内容:{body}"
#         print(msg)
# obj1 = MessageInfo()
# obj1.city = "兰州"
# obj1.send_email("wupeiqi@live.com", "下班了")
# obj1.send_dingding("xxxxx@live.com", "房价了")
# obj2 = MessageInfo()
# obj2.city = "赣州"
# obj2.send_email("xxxxx@live.com", "房价了")
# obj2.send_wechat("xxxxx@live.com", "房价了")

#------------------------------------------------------------
# 定义类
# class MessageInfo:
#
#     # 初始化方法
#     def __init__(self, city):
#         self.city = city
#         self.company = "联通"
#     # 方法
#     def send_email(self, to, body):
#         msg = f"{self.city} 给{to}发送邮件，内容:{body}"
#         print(msg)
#
# # 1.创建空对象 obj
# # 2.自动执行 __init__方法   (obj,"北京")
# obj = MessageInfo("北京")
# # print(MessageInfo)    # <class '__main__.MessageInfo'>
# # print(MessageInfo("北京"))   # <__main__.MessageInfo object at 0x0000020BA919FEB0>
#
# # 调用方法
# obj.send_email("武沛齐", "下班了")   # 北京 给武沛齐发送邮件，内容:下班了
#
# obj2 = MessageInfo("上海")
# obj2.send_email("武沛齐", "下班了")  # 上海 给武沛齐发送邮件，内容:下班了

# ______________________________________________________________________________
# 面向对象三大特性
# 封装，将数据打包放到对象中。
# 继承，子承父业。
# 多态，python默认支持多态。

# 1.封装
# 将数据封装到对象
# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# obj1 = User("李杰", 19)
# obj2 = User("周三", 19)
# obj3 = User("张开", 19)
# -----------------------------------
# 将同一类的方法，封装到一个类中
# class Message:
#     def email(self):
#         pass
#
#     def sms(self):
#         pass
#
#     def dingding(self):
#         pass
#
#
# class SaveInfo:
#
#     def txt(self):
#         pass
#
#     def excel(self):
#         pass
#
#     def db(self):
#         pass

#_______________________________________________________
# 2.继承
# class Base:        # 父类，基类
#     pass
#
# class Info(Base):  # 子类，派生类
#     pass

# _____________________________________

# class Top:
#     def f0(self):
#         print("f0")
#         pass
#
# class Base(Top):  # 父类，基类
#     def f1(self):
#         print("f1")
#
# class Info(Base):  # 子类，派生类
#     def f2(self):
#         print("f2")
#
# obj = Info()
# obj.f2()
# obj.f1()
# obj.f0()

# ------------------------------------------------
# class Base:
#     def f1(self):
#         print("base.f1")
#
#     def f2(self):
#         print("base.f2")
#         self.f1()
#
# class Info(Base):
#     def f1(self):
#         print("Info.f1")
#
#         def f2(self):
#             print("info.f2")
#             self.f1()
#
# obj1 = Base()
# obj1.f2()  # base.f2     base.f1
#
# obj2 = Info()
# obj2.f2()  # Info.f2    Info.f1
# 重点：不要认为self代指的就是当前类；一定要看self是谁？是哪个类创建的对象。
# ------------------------------------------------------------
# class Base:
#     def f1(self):
#         print("base.f1")
#
#     def f2(self):
#         print("base.f2")
#         self.f1()
# class Info(Base):
#     def f1(self):
#         print("Info.f1")
#
# obj1 = Base()
# obj1.f2()  # base.f2      base.f1
# obj2 = Info()
# obj2.f2()  # base.f2      Info.f1

# _______________________________________________
# class BaseServer:
#     def run_server(self):
#         self.handler()
#
#     def handler(self):
#         pass
#
# class Server(BaseServer):
#     def handler(self):
#         self.process()
#
#     def process(self):
#         print(123)
#
# class Mixin:
#     def process(self):
#         print("999")
# class ThreadingServer(Mixin, Server):
#     pass
#
# obj = ThreadingServer()
# obj.run_server()  # 999
# # 一定要时刻知道，self是那个类的对象。
# --------------------------------------------------

# 3.对于Python语言来，天生支持多态。(Python这种编程语言，支持鸭子模型（闭眼听，只要能呱呱叫的就是鸭子）)
# def func(a1):
#     print(a1)
#
# func(1)
# func("sdfdsf")
# func([111,22,33])
# func((11,22,33,44))

# --------------------------------------------------
# 各种成员
# python内部一般有三类成员：
# 变量
# 方法
# 属性

# 1.变量
# class Info:
#     city = "北京"  # 类变量
#
#     def __init__(self, name):
#         self.name = name  # 实例变量
#         self.age = 19  # 实例变量
#
# obj = Info("武沛齐")
# print(obj.name, obj.age)  # 武沛齐 19     对象调用
# print(Info.city)  # 北京      类调用
# print(obj.city)   # 北京      对象调用

# ----------------------------------------------------
# 2.方法
# 绑定方法
# 静态方法
# 类方法

# class Info:
#     def fetch(self):  # 绑定方法; 创建对象再调用; 至少有个self参数
#         pass
#
#     @staticmethod
#     def push():  # 静态方法; 类进行调用+支持对象调用；可以有任意个参数
#         pass
#
#     @classmethod  # 类方法; 类进行调用+支持对象调用；至少有一个cls参数
#     def pull(cls):
#         pass
#
# obj = Info()
# obj.fetch()
#
# Info.push()
# obj.push()
#
# Info.pull()
# obj.pull()

# 适合绑定方法的场景：在对象中封装值，在方法中读取对象的值。
# 适合静态方法的场景：方法中不使用对象的值，则直接使用静态方法。
# class Info:
#     @staticmethod
#     def fetch():
#         print(123)
# Info.fetch()

# 适合类方法的场景：方法内部如果需要使用当前类的话
# class Info:
#     @classmethod
#     def fetch(cls):
#         print(cls)  # <class '__main__.Info'>
# Info.fetch()

# --------------------------------------------------------------
# 属性
# class Info:
#     def __init__(self):
#         self._name = "123"
#
#     @property
#     def get_name(self):
#         return self._name
#
#     @get_name.setter
#     def get_name(self, value):
#         print("设置", value)
#         self._name = value
#
#     @get_name.deleter
#     def get_name(self):
#         del self._name
#
#
# obj = Info()
# ret = obj.get_name    # @property
# obj.get_name = 999    # @get_name.setter
# print(obj.get_name)  # 999
#
# del obj.get_name      # @get_name.deleter
# print(obj.get_name)   # AttributeError: 'Info' object has no attribute '_name'
# print(ret)              # 123

# -------------------------------------------------------------

class Info:
    def getx(self):
        return 123
    def setx(self, value):
        print(value)
    def delx(self):
        pass

    x = property(getx, setx, delx, "I'm the 'x' property.")   # 最后一个为注释  如果不用某个方法则设为None x = property(getx, None, None, "I'm the 'x' property.")
# obj = Info()
# obj.x   # getx
# print(Info.x)  # <property object at 0x000001C88F4CE930>
# print(Info.x.__doc__)  # I'm the 'x' property.
# print(obj.x)
# obj.x = 666  # setx
# del obj.x  # delx

# print(Info.x, type(Info.x)) # <property object at 0x000001A4087FACF0> <class 'property'>
# Info.x = 111
# print(Info.x)  # 111

# obj = Info()
# print(obj.x)  # 111
# obj.x = 666    # 666
# print(obj.x)  # 123
# print(obj.getx()) # 123

# ----------------------------------------------
# 特殊成员
# __init__，初始化方法。
# class Foo:
#     def __init__(self, name):
#         self.name = name
# obj = Foo("联通")
# ---------------------------------
# __new__，构造方法，创建对象。
# class Foo:
#     def __init__(self, name):
#         self.name = name
#
#     def __new__(self, name):
#         empty_object = object.__new__(self)
#         return empty_object
# # 1.创建空对象
# # 2.再去执行 __init__ 做初始化
# obj = Foo("联通")
# print(obj.name)
# ---------------------------------------

# __call__ 方法，对象() 自动执行call方法
# class Foo:
#     def __init__(self, name):
#         self.name = name
#
#     def ff(self):
#         pass
#
#     def __call__(self):
#         pass
#
# obj = Foo('iii')
# obj.ff()
# obj()
# ---------------------------------
# class Context:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __call__(self, *args, **kwargs):
#         print(self.name)
#         print(self.age)
# def hanlder():
#     pass
#
# def start(xxx):
#     xxx()
#
# if __name__ == '__main__':
#     obj = Context("联通", 19)
#     start(obj)
#     start(hanlder)

# -------------------------------------------
# __dict__，用于获取对象中成员
# class Context:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# ctx = Context("联通", 100)
# print(ctx.name) # 联通
# print(ctx.age)  # 100
# print(ctx.__dict__)  # {'name': '联通', 'age': 100}
# --------------------------------------------------------
# __str__，输出对象
# class Context:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __str__(self):
#         return f"{self.name}-{self.age}"
#
# ctx = Context("联通", 100)
# print(ctx, type(ctx))  # 联通-100  # <class '__main__.Context'>

# ------------------------------------------------------
# __getitem__、__setitem__、__delitem__
# class Context:
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __getitem__(self, item):
#         print(item)
#
#
#     def __setitem__(self, key, value):
#         print(key, value)
#
#
#     def __delitem__(self, key):
#         print(key)
#
# ctx = Context("联通", 100)
# ctx[0]  # 自动执行__getitem__
# ctx[1] = 123  # 自动执行 __setitem__
# del ctx[0]  # 自动执行 __delitem__

# -----------------------------------------------------
# __enter__、__exit__
# with open('...') as f:
#     pass

# class Context:
#
#     def __init__(self, file_path, mode):
#         self.file_path = file_path
#         self.mode = mode
#         self.encoding = 'utf-8'
#
#         self.file_object = None
#
#     def __enter__(self):
#         # 打开文件 、 链接  、数据库操作
#         self.file_object = open(self.file_path, mode=self.mode, encoding=self.encoding)
#         return self
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         # 关闭 or 结束
#         self.file_object.close()
#
#     def send(self):
#         self.file_object.write("发送\n")
#
#     def read(self):
#         self.file_object.write("发送22\n")
#
#
# with Context("qqqqq.txt", "a") as obj:
#     obj.send()
#     obj.read()

# ----------------------------------------------------------
# __add__
# class Info:
#
#     def __init__(self, number):
#         self.num = number
#
#     def __add__(self, other):
#         # return self.num + other.num
#         return Info(self.num + other.num)
#
# obj1 = Info(10)
# obj2 = Info(20)
#
# result = obj1 + obj2  # obj1.__add__(obj2)
# print(result, result.num)  # <__main__.Info object at 0x00000297D8DEBE50> 30

# -------------------------------------------------------------
# __xx表示是私有，私有的只有内部才能访问。(父类中的私有成员子类无法调用)
# class Info:
#     city = "北京"
#     __xx = "xxx"
#
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#
#     def show(self):
#         print(self.__age)
#         print(self.__xx)
#         print(Info.__xx)
#
#
# obj = Info("联通", 100)
# obj.show()
# # 虽然私有属性在类外部不能直接访问，但 Python 并没有真正的私有属性。
# # 你可以通过 _ClassName__private_attr 的形式来访问经过名称重整的私有属性
# print(obj._Info__age)  # 100
# ----------------------------------------------------
# class Base(object):
#     def __data(self):
#         print("base.__data")
#
#     def num(self):
#         print("base.num")
#         self.__data()    # 在父类中可以被调用（子类通过num间接调用）
#
# class Foo(Base):
#     def func(self):
#         self.num()
#         #self.__data()     # 在子类中不可调用 # AttributeError: 'Foo' object has no attribute '_Foo__data'.
# obj = Foo()
# obj.func()



# ---------------------------------------------------------------------
# 嵌套
# class Student:
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# s1 = Student("武沛齐", 19)
# s2 = Student("张开", 20)
# s3 = Student("李杰", 20)
#
# class Cls:
#     def __init__(self, title):
#         self.title = title
#         self.stu_list = []
#
# c1 = Cls("三年级2班")
# c2 = Cls("六年级1班")
# c1.stu_list.append(s1)
# c1.stu_list.append(s2)
# c2.stu_list.append(s3)
#
# class School:
#     def __init__(self, city, cls):
#         self.city = city
#         self.cls_object = cls
#
#
# obj = School("北京朝阳", c1)
# print(obj.city)  # "北京朝阳"
# print(obj.cls_object)  #  班级对象（title,stu_list)
# print(obj.cls_object.title)  # "三年级2班"
# print(obj.cls_object.stu_list)  # [学生对象（name,age),学生对象,]
#
# print(obj.cls_object.stu_list[0].name)
# print(obj.cls_object.stu_list[0].age)
# print(obj.cls_object.stu_list[1].name)
# print(obj.cls_object.stu_list[1].age)
# ---------------------------------------------

# 几个内置函数
# callable   是否可执行()
# def func():
#     pass
#
# class Foo:
#     def __call__(self, *args, **kwargs):
#         pass
#
# obj = Foo()
# v1 = callable(func)
# print(v1)  # True
#
# v2 = callable(Foo)
# print(v2)  # True
#
# v3 = callable(obj)
# print(v3)  # True

# ------------------------------------------
# issubclass  判断子类
# class Base:
#     pass
#
# class Bar(Base):
#     pass
#
# class Foo(Bar):
#     pass
#
# class Func:
#     pass
#
# res = issubclass(Bar, Base)
# print(res)  # True
# res = issubclass(Foo, Base)
# print(res)  # True
# res = issubclass(Foo, Bar)
# print(res)  # True
# res = issubclass(Foo, Func)
# print(res)  # False
# ------------------------------------
# isinstance
# isinstance(object, classinfo)是Python中的一个内置函数，用于检查一个对象是否是一个已知的类型，或者是该类型的子类的一个实例
# object：需要检查的对象。
# classinfo：可以是单个类型，或者是包含多个类型的元组。如果是元组，那么只要 object 是元组中任何一个类型的实例，isinstance() 就会返回 True
# class Base:
#     pass
#
# class Bar(Base):
#     pass
#
# class Foo(Bar):
#     pass
#
# class Fnn():
#     pass
#
# obj = Foo()
#
# res = isinstance(obj, Fnn)
# print(res)  # False
# res = isinstance(obj, Foo)
# print(res)   # True
# res = isinstance(obj, Bar)
# print(res)   # True
# res = isinstance(obj, Base)
# print(res)  # True
# res = isinstance(obj, (Bar, Base, Fnn))
# print(res)   # True
# print(isinstance("2", str))   # True

# if type(obj) == Foo:
#     print("Foo对象")
# else:
#     print("不是")
# -------------------------------------------------
# super 根据类的继承关系，向后继续去找成员(调用父类方法)
# super根据 mro 的顺序向后找。（c3算法）
# class Base:
#     def f1(self):
#         print('f1')
#
#     def f2(self):
#         print('f2')
#
# class Foo(Base):
#     def f1(self):
#         print('Foo.f1')
#         super().f1()
#         super().f2()
#
# obj = Foo()
# obj.f1()
# print(Foo.__mro__)  # (<class '__main__.Foo'>, <class '__main__.Base'>, <class 'object'>)

# ______________________________________________________________
# class Base:
#     def f1(self):
#         print('Base.f1')
#
#     def f2(self):
#         print('Base.f2')
#
# class Foo:
#     def f1(self):
#         print('Foo.f1')
#         super().f2()
# class Person(Foo, Base):
#     def run(self):
#         print("Person.run")
#
# obj = Person()  # [Person, Foo, Base]
# obj.run()
# obj.f1()  # Foo.f1   # Base.f2
# print(Person.__mro__)    # (<class '__main__.Person'>, <class '__main__.Foo'>, <class '__main__.Base'>, <class 'object'>)
# ---------------------------------------------------------------
# 约束
# class Message(object):
#
#     def execute(self):
#         """发送消息会执行此方法"""
#         raise NotImplementedError("必须实现此方法")
# class DingDing(Message):
#     def execute(self):
#         print("实现发送钉钉消息")
#
# class Wechat(Message):
#     def execute(self):
#         print("发送微信消息")
#
# obj = DingDing()
# obj.execute()

# --------------------------------------------------------------------------------
# 迭代器类型的定义：
# 1.当类中定义了 __iter__ 和  __next__ 两个方法
# 2.__iter__ 方法需要返回对象本身，即：self
# 3.__next__ 方法，返回下一个数据，如果没有数据了，则需要抛出StopIteration的异常

# 创建 迭代器类型：
class IT(object):
    def __init__(self):
        self.counter = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.counter += 1
        if self.counter == 3:
            raise StopIteration()
        return self.counter

# 根据类实例化创建一个迭代器对象
obj = IT()
# print(obj)  # <__main__.IT object at 0x0000026F6F1CFFD0>
# obj2 = obj.__iter__()
# print(obj2)  # <__main__.IT object at 0x0000026F6F1CFFD0>

# v1 = obj.__next__()  # 1
# v2 = obj.__next__()  # 2
# v2 = obj.__next__()  # 抛出异常

# v1 = next(obj)  # v1 = obj.__next__()
# v2 = next(obj)  # v2 = obj.__next__()
# v3 = next(obj)  # v3 = obj.__next__()  # 抛出异常

# obj1 = IT()
# for item in obj:   # 首先会执行迭代器对象的__iter__方法并获取返回值，一直去反复的执行 next(对象)
#     print(item)  # 1  # 2
# --------------------------------------------------------------------------
# 创建生成器函数
# def func():
#     yield 1
#     yield 2
# 创建生成器对象（内部是根据生成器类generator创建的对象），生成器类的内部也声明了：__iter__、__next__方法
# obj1 = func()
#
# v1 = next(obj1)
# v2 = next(obj1)
# v3 = next(obj1)  # StopIteration
# obj2 = func()
# for item in obj2:
#     print(item)
# 如果按照迭代器的规定来看，其实生成器类也是一种特殊的迭代器（生成器也是一个中特殊的迭代器）。

# -----------------------------------------------
# 可迭代对象
# 如果一个类中有__iter__方法且返回一个迭代器对象，则我们称以这个类创建的对象为可迭代对象。
# class IT(object):   # 迭代器类
#     def __init__(self):
#         self.counter = 0
#
#     def __iter__(self):
#             return self
#
#     def __next__(self):
#         self.counter += 1
#         if self.counter == 3:
#             raise StopIteration()
#         return self.counter
#
# class Foo(object):
#     def __iter__(self):
#         return IT()  # 迭代器对象（生成器对象）
#
# obj = Foo() # obj是可迭代对象
# 可迭代对象是可以使用for来进行循环，在循环的内部其实是先执行__iter__方法，获取其迭代器对象，然后再在内部执行这个迭代器对象的next功能，逐步取值。
# for item in obj:
#     print(item)
#
# print(dir(obj))
# v2 = obj.__iter__()
# print(dir(v2))
# print(v2.__next__())
# print(v2.__next__())

# -------------------------------------------------------------------
# from collections.abc import Iterator, Iterable
#
# v1 = [11, 22, 33]
# print(isinstance(v1, Iterator))  # False，判断是否是迭代器；判断依据是__iter__ 和 __next__。
# print(isinstance(v1, Iterable))  # True，判断是否可迭代；判断依据是是否有__iter__且返回迭代器对象。
#
# v2 = v1.__iter__()
# print(isinstance(v2, Iterator))  # True
# print(isinstance(v2, Iterable))  # True