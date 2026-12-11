# 全排列

- 来源：[https://leetcode.cn/problems/permutations/](https://leetcode.cn/problems/permutations/)
- 难度：中等
- 问题类型与标签：回溯、数组

## 题意简述

给定互不相同的整数，列出它们的所有排列。

## 本地输入格式

第一行输入整数 n，第二行输入 n 个互不相同的整数。

## 本地输出格式

输出一个紧凑 JSON 数组；每个元素是一种排列，所有排列按整数数组的字典序升序排列。

## 数据范围

1 ≤ n ≤ 6；每个整数满足 −10 ≤ x ≤ 10。

## 示例

**输入**

```text
2
2 1
```

**输出**

```text
[[1,2],[2,1]]
```

[tests/02.in](tests/02.in) · [tests/02.out](tests/02.out)
