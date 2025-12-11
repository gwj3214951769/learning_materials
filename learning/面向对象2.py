class Foo(object):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        return 123

    # def __getattr__(self, attr):
    #     print('---->', attr)
    #     return 999

    def __getattribute__(self, attr):
        print('---->', attr)
        return 888

obj = Foo('aaa', 19)

print(obj.xxxx)  # 访问不存在的成员时 触发 __getattr__
print(obj.name)  # 只要执行 对象.xxxx都会执行__getattribute__  不管xxxx有没有

# object中的__getattribute__在内部处理机制：对象中有值，返回；对象中没有值，报错。


#--------------------------------------
# 创建类：方式1
# class Foo(object):
#     v1 = 123
#
#     def func(self):
#         return 999


# 创建类：方式2
# 类名 = type("类名“, (父类,), {成员} )
Foo = type('Foo', (object,), {'v1': 123, 'func': lambda self: 999})
print(type(Foo))  # <class 'type'>
obj = Foo()
print(obj.v1)
print(obj.func())


class MyType(type):

    def __new__(cls, name, bases, attrs):
        print(cls, name, bases, attrs)
        # del attrs['v1']
        # attrs['dex'] = "xxxx"
        xx = super().__new__(cls, name, bases, attrs)
        print("创建类", xx)   # 创建类 <class '__main__.Foo'>
        return xx

    def __call__(cls, *args, **kwargs):
        print("执行type的call")
        obj = cls.__new__(cls, *args, **kwargs)
        print("---")
        cls.__init__(obj, *args, **kwargs)
        return obj



# Foo = MyType('Foo', (object,), {'v1': 123, 'func': lambda self: 999})
# print(Foo)    # <class '__main__.Foo'>

# metaclass默认为type
# <class '__main__.MyType'> Foo (<class 'object'>,) {'__module__': '__main__', '__qualname__': 'Foo', 'v1': 123, 'func': <function Foo.func at 0x000001C1FFB5FBE0>}
class Foo(object, metaclass=MyType):
    v1 = 123

    def func(self):
        pass


class Info(object):
    pass


# <class '__main__.MyType'> Base (<class '__main__.Info'>,) {'__module__': '__main__', '__qualname__': 'Base'}
class Base(Info, metaclass=MyType):
    def __init__(self):
        print("初始化")

    def __new__(cls, *args, **kwargs):
        print("实例化类的对象")
        return object.__new__(cls)

    def __call__(self, *args, **kwargs):
        print("Base.call")




# <class '__main__.MyType'> Bar (<class '__main__.Base'>,) {'__module__': '__main__', '__qualname__': 'Bar'}
# class Bar(Base):
#     pass

# 类中或父类中指定了metaclass，当前类或子类都是由metaclass创建的类
# 类是由MyType创建出来  类其实是MyType类实例化的对象
# Base是类，MyType类的对象  Base()  MyType()()  -> 类实例化出来的对象    对像()
obj = Base()
print(type(obj), obj())


d = {'v1': 123, 'func': lambda self: 999}
print(list(d.items()))