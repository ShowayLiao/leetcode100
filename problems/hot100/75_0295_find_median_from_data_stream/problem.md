# 75. 数据流的中位数

- 来源：[LeetCode 295](https://leetcode.cn/problems/find-median-from-data-stream/)
- 难度：困难
- 类型与标签：数据流、堆、设计

## 题意概述

维护一个初始为空的整数集合，允许重复。`addNum x` 加入一个 x，`findMedian` 查询所有已加入数的中位数。按升序排列后，奇数个数取中间项，偶数个数取中间两项的平均值。

## 本地输入格式（ACM）

第一行输入操作数 q，接下来 q 行每行一个操作，格式为 `addNum x` 或 `findMedian`。

## 本地输出格式

每次查询单独输出一行，固定保留一位小数。加入操作无输出。若没有查询，则不输出任何内容。

## 约束

1 ≤ q ≤ 50000，-100000 ≤ x ≤ 100000。每次查询前至少加入过一个数。

## 示例

**输入**

```text
5
addNum 1
addNum 2
findMedian
addNum 3
findMedian
```

**输出**

```text
1.5
2.0
```

[tests/01.in](tests/01.in) · [tests/01.out](tests/01.out)
