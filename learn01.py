def wrapper(func):
    # TODO: 返回一个新函数
    # 新函数要做三件事：
    # 1. 打印 "开始执行"
    # 2. 调用原来的 func()
    # 3. 打印 "执行完毕"
    def new_func():
        print("开始打印")
        
        func()
        
        print("执行完毕")
    
    return new_func 

def say_hello():
    print("Hello!")


@wrapper
def say_bye():
    print("Bye!")
# 用法
new_func = wrapper(say_hello)
new_func()

say_bye()
# 期望输出：
# 开始执行
# Hello!
# 执行完毕