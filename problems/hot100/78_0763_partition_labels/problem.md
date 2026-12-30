# 78. 划分字母区间

- 来源：[LeetCode 763](https://leetcode.cn/problems/partition-labels/)
- 难度：中等
- 类型与标签：字符串、哈希表、贪心

## 题意概述

将字符串切成尽可能多的非空连续片段，要求每种字母只能出现在其中一个片段中。所有片段按顺序拼接后必须得到原串。

## 本地输入格式（ACM）

输入一行由小写英文字母组成的字符串 s。

## 本地输出格式

按片段出现的顺序，在一行内输出各段长度，相邻整数用一个空格分隔。

## 约束

1 ≤ len(s) ≤ 500。

## 示例

**输入**

```text
ababcbacadefegdehijhklij
```

**输出**

```text
9 7 8
```

[tests/01.in](tests/01.in) · [tests/01.out](tests/01.out)
