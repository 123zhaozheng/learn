# 学习笔记 - 2026-01-05

## 今日学习主题
Python 基础概念复习与澄清

---

## 掌握的知识点

### 1. for 循环中的变量
- `for i in data` 中的 `i` 是**元素值**，不是索引
- 如需索引，使用 `enumerate()`：`for i, v in enumerate(data)`

### 2. 列表推导式语法
```python
[表达式 for 变量 in 可迭代对象 if 条件]

# 示例：取偶数并平方
[x ** 2 for x in data if x % 2 == 0]
```

### 3. 运算符区分
- `=`：赋值
- `==`：比较相等

### 4. Python 作用域规则
| 结构 | 创建新作用域？ |
|------|--------------|
| `def` 函数 | ✅ 是 |
| `class` 类 | ✅ 是 |
| `for` 循环 | ❌ 否 |
| `if` 语句 | ❌ 否 |
| `while` 循环 | ❌ 否 |

### 5. 跨作用域访问变量
- `global`：函数内访问全局变量
- `nonlocal`：嵌套函数内访问外层函数变量

### 6. 闭包 (Closure)
- 闭包 = 函数 + 它捕获的外部变量
- 外层函数执行完后，被捕获的变量不会销毁
- 每次调用外层函数会创建独立的闭包环境

```python
def make_counter():
    count = 0
    def add():
        nonlocal count
        count += 1
        return count
    return add

counter = make_counter()
counter()  # 1
counter()  # 2
```

---

## 之前的理解误区
- ❌ 以为 `for i in data` 的 `i` 是索引
- ❌ 列表推导式语法顺序记错
- ✅ 现已纠正

---

## 待继续学习
- Python 基础和高阶用法完整学习
