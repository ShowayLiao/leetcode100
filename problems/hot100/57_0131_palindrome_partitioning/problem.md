# 分割回文串

- 来源：[https://leetcode.cn/problems/palindrome-partitioning/](https://leetcode.cn/problems/palindrome-partitioning/)
- 难度：中等
- 问题类型与标签：回溯、字符串、动态规划

## 题意简述

把给定字符串切分成若干非空子串，要求每个子串都是回文，列出全部切分方案。

## 本地输入格式

输入一个仅含小写英文字母的字符串 s。

## 本地输出格式

输出一个紧凑 JSON 数组；每个元素是由若干子串组成的数组。方案按子串数组的字典序升序排列。

## 数据范围

1 ≤ |s| ≤ 12；s 仅含小写英文字母。

## 示例

**输入**

```text
aab
```

**输出**

```text
[["a","a","b"],["aa","b"]]
```

[tests/03.in](tests/03.in) · [tests/03.out](tests/03.out)
