# 76. 数组中的第 K 个最大元素

- 来源：[LeetCode 215](https://leetcode.cn/problems/kth-largest-element-in-an-array/)
- 难度：中等
- 类型与标签：数组、堆、快速选择

## 题意概述

把数组按从大到小排列，求第 k 个位置上的值。重复出现的数每次都占一个位置。

## 本地输入格式（ACM）

第一行输入整数 n 和 k，第二行输入 n 个用空格分隔的整数。

## 本地输出格式

输出第 k 大的整数。

## 约束

1 ≤ k ≤ n ≤ 100000，元素在 -10000 到 10000 之间。

## 示例

**输入**

```text
6 2
3 2 1 5 6 4
```

**输出**

```text
5
```

[tests/01.in](tests/01.in) · [tests/01.out](tests/01.out)
