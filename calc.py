#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简易控制台计算器
支持加、减、乘、除四则运算。

用法：在提示符后输入算式，例如  3 + 4
     输入 h 查看帮助，输入 q 退出。
"""

import sys

# Windows 控制台默认使用 GBK 编码，遇到它编码不了的字符会直接崩溃。
# 这里让无法显示的字符降级处理，保证程序不会因为一个符号就退出。
try:
    sys.stdout.reconfigure(errors="replace")
except (AttributeError, OSError):
    pass

# 支持的运算符，key 是符号，value 是 (显示名, 计算函数)
OPERATORS = {
    "+": ("加", lambda a, b: a + b),
    "-": ("减", lambda a, b: a - b),
    "*": ("乘", lambda a, b: a * b),
    "/": ("除", lambda a, b: a / b),
}

# 常见的别名，统一转换成上面的标准符号
ALIASES = {
    "×": "*", "x": "*", "X": "*",
    "÷": "/",
    "－": "-", "＋": "+",
}


def format_number(value):
    """把结果格式化得好看一点：整数不显示小数点，小数最多保留 10 位。"""
    if value == int(value):
        return str(int(value))
    return f"{round(value, 10):g}"


def parse(text):
    """
    解析用户输入的算式，返回 (左操作数, 运算符, 右操作数)。
    解析失败时抛出 ValueError，并附带给用户看的提示。
    """
    # 先把别名换成标准符号，再去掉所有空格
    for alias, standard in ALIASES.items():
        text = text.replace(alias, standard)
    text = text.replace(" ", "")

    # 从左往右找运算符。从第 1 位开始找，这样 -5+3 里开头的负号不会被当成减号
    for i in range(1, len(text)):
        if text[i] in OPERATORS:
            left, op, right = text[:i], text[i], text[i + 1:]
            if not right:
                raise ValueError(f"'{op}' 后面还缺一个数字")
            try:
                return float(left), op, float(right)
            except ValueError:
                raise ValueError("数字部分看不懂，请检查是否有多余的字符")

    raise ValueError("没找到运算符，请输入类似 3 + 4 的算式")


def calculate(left, op, right):
    """执行运算。除数为零时抛出 ZeroDivisionError。"""
    if op == "/" and right == 0:
        raise ZeroDivisionError("除数不能为 0")
    return OPERATORS[op][1](left, right)


def print_help():
    print()
    print("  可用运算：  +  加      -  减      *  乘      /  除")
    print("  输入示例：  3 + 4        12.5 * 2       100 / 8       -5 + 3")
    print("  其他命令：  h  显示帮助      q  退出程序")
    print()


def main():
    print("=" * 42)
    print("           简 易 计 算 器")
    print("=" * 42)
    print("输入算式后回车，例如：3 + 4")
    print("输入 h 查看帮助，输入 q 退出。")
    print("-" * 42)

    while True:
        try:
            text = input(">>> ").strip()
        except (EOFError, KeyboardInterrupt):
            # 用户按了 Ctrl+C 或 Ctrl+Z，当作正常退出
            print("\n再见！")
            break

        if not text:
            continue

        command = text.lower()
        if command in ("q", "quit", "exit", "退出"):
            print("再见！")
            break
        if command in ("h", "help", "?", "帮助"):
            print_help()
            continue

        try:
            left, op, right = parse(text)
            result = calculate(left, op, right)
        except ZeroDivisionError as e:
            print(f"  [错误] {e}")
        except ValueError as e:
            print(f"  [错误] {e}")
        else:
            name = OPERATORS[op][0]
            print(f"  {format_number(left)} {op} {format_number(right)} = {format_number(result)}    （{name}）")


if __name__ == "__main__":
    main()
