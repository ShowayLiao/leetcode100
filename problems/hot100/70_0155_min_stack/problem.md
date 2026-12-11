# 70. 最小栈

- 来源：https://leetcode.cn/problems/min-stack/
- 难度：中等
- 类型与标签：栈、数据结构、设计

## 题意概述

设计一个整数栈，支持压入、弹出、查询栈顶和查询当前最小值。每个操作按输入顺序执行；查询操作需要输出对应结果。

## 本地输入格式（ACM）

第一行输入操作数 q。接下来输入 q 行，每行是一条操作，格式为 push x、pop、top 或 getMin。

## 本地输出格式

对每条 top 或 getMin 操作，按顺序输出一个结果，每个结果占一行。push 和 pop 不产生输出。若没有查询操作，则输出为空。

## 约束

- 1 <= q <= 100000。
- push x 中的整数满足 -1000000000 <= x <= 1000000000。
- 输入保证执行 pop、top 或 getMin 时栈非空。

## 示例

**输入**

```text
7
push -2
push 0
push -3
getMin
pop
top
getMin
```

**输出**

```text
-3
0
-2
```

[tests/03.in](tests/03.in) · [tests/03.out](tests/03.out)
