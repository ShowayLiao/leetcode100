# 搜索二维矩阵

- 来源：[LeetCode 中文题目](https://leetcode.cn/problems/search-a-2d-matrix/)
- 难度：中等
- 类型/标签：矩阵、数组、二分查找

## 题意摘要

在行内递增且跨行有序的矩阵中判断目标值是否存在。

## 输入格式

第一行输入行数 r 和列数 c。接下来输入 r 行，每行 c 个整数。最后一行输入目标值 target。矩阵每行非递减排列，且每行首元素大于上一行末元素。

## 输出格式

目标值存在时输出小写 true，否则输出小写 false。

## 约束

1 ≤ r, c ≤ 100；矩阵元素和 target 均在 [-10000, 10000] 内。

首个本地示例见 [tests/01.in](tests/01.in) 和 [tests/01.out](tests/01.out)，全部用例位于 tests/。
