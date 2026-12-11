# 在排序数组中查找元素的第一个和最后一个位置

- 来源：[LeetCode 中文题目](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/)
- 难度：中等
- 类型/标签：数组、二分查找

## 题意摘要

在非递减数组中定位目标值连续出现区间的左右端点。

## 输入格式

第一行输入整数 n 和目标值 target。第二行输入 n 个非递减整数。n 为 0 时，第二行为空行。

## 输出格式

输出两个以空格分隔的 0 起始下标，依次表示目标值首次和最后一次出现的位置。若目标值不存在，输出 -1 -1。

## 约束

0 ≤ n ≤ 100000；数组元素和 target 均在 [-10^9, 10^9] 内。

## 示例

**输入**

```text
5 2
1 2 2 2 3
```

**输出**

```text
1 3
```

[tests/04.in](tests/04.in) · [tests/04.out](tests/04.out)
