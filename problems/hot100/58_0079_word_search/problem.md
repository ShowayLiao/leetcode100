# 单词搜索

- 来源：[https://leetcode.cn/problems/word-search/](https://leetcode.cn/problems/word-search/)
- 难度：中等
- 问题类型与标签：回溯、矩阵、字符串

## 题意简述

判断单词能否沿网格中的上下左右相邻单元格依次组成；同一条路径不能重复使用单元格。

## 本地输入格式

第一行输入行数 r 和列数 c。接下来 r 行每行输入一个长度为 c 的大写字母字符串，最后一行输入待查找的大写单词。

## 本地输出格式

若存在符合要求的路径，输出 JSON 布尔值 `true`；否则输出 `false`。

## 数据范围

1 ≤ r, c ≤ 6；1 ≤ 单词长度 ≤ 15；网格和单词仅含大写英文字母。

## 示例

**输入**

```text
2 2
AB
CD
ABDC
```

**输出**

```text
true
```

[tests/02.in](tests/02.in) · [tests/02.out](tests/02.out)
