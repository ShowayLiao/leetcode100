# 课程表

- 来源：https://leetcode.cn/problems/course-schedule/
- 难度：中等
- 类型/标签：图；拓扑排序、环检测
- 题目摘要：判断给定的先修课程关系是否允许完成所有课程。

## 本地 ACM 输入输出协议

第一行包含 n 和 m，分别表示课程数和先修关系数。接下来的 m 行各包含 course prerequisite，表示必须先修完 prerequisite 才能学习 course。课程编号为 0 到 n-1。若所有课程都可以完成，输出 true；若这些关系中存在环，输出 false。

## 约束

1 <= n <= 2000。0 <= m <= 5000。每对关系中的课程编号均有效。输入中可能出现重复关系。

## 示例

**输入**

```text
3 3
1 0
2 1
0 2
```

**输出**

```text
false
```

[tests/05.in](tests/05.in) · [tests/05.out](tests/05.out)
