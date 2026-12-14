# nolocal上一级作用域
name = 'root'

def outer():
    name = 'alex'

    def func():
        nonlocal name
        name = "张三"

        def inner():
            nonlocal name
            name = 123

        inner()
        print(name)

    func()
    print(name)

outer()  # 123 # 123
print(name)  # root



