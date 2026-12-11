# 电话号码的字母组合

- 来源：[https://leetcode.cn/problems/letter-combinations-of-a-phone-number/](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/)
- 难度：中等
- 问题类型与标签：回溯、字符串

## 题意简述

按电话按键映射，把数字串转换成所有可能的字母组合。数字 2 至 9 分别对应常见电话键盘上的字母。

## 本地输入格式

输入一个仅含数字 2 至 9 的字符串。为表示空字符串，本地协议用单独的 `-` 代替空输入。

## 本地输出格式

输出一个紧凑 JSON 字符串数组，所有组合按字典序升序排列；输入为 `-` 时输出 `[]`。

## 数据范围

数字串长度为 0 至 4；非空时只含数字 2 至 9。

## 示例

**输入**

```text
23
```

**输出**

```text
["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

[tests/02.in](tests/02.in) · [tests/02.out](tests/02.out)
