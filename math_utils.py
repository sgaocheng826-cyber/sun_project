"""简单数学工具函数，供面试练习与单元测试示例。"""


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    """整数乘法（用于分支练习：仅在 feature/multiply 分支包含此函数）。"""
    return a * b


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
