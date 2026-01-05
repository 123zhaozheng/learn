def wrapper(func(*arg,**kwargs)):
    def new_func(*args,**kwargs):
        print("开始执行")
        func(*args,**kwargs)
        print("执行完毕")
    return new_func 