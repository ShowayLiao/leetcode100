# 82. 分割等和子集

- 来源：[LeetCode 416](https://leetcode.cn/problems/partition-equal-subset-sum/)
- 难度：中等
- 类型与标签：数组、动态规划、背包问题

## 题意概述

判断能否把数组中的元素分成两组，使两组的元素和相等。每个位置恰好分到一组，相同数值可以分开。

## 本地输入格式（ACM）

第一行输入数组长度 n，第二行输入 n 个用空格分隔的整数。

## 本地输出格式

成立时输出小写 `true`，否则输出小写 `false`。

## 约束

1 ≤ n ≤ 200，每个元素均为 1 到 100 之间的整数。

## 示例

**输入**

```text
4
1 5 11 5
```

**输出**

```text
true
```

[tests/01.in](tests/01.in) · [tests/01.out](tests/01.out)
