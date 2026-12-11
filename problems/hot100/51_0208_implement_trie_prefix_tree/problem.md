# 实现 Trie（前缀树）

- 来源：https://leetcode.cn/problems/implement-trie-prefix-tree/
- 难度：中等
- 类型/标签：数据结构；Trie、字符串、设计
- 题目摘要：维护已插入的小写单词，并支持查询单词是否存在以及查询前缀是否存在。

## 本地 ACM 输入输出协议

第一行是操作数 q。接下来的 q 行每行包含一个操作和一个小写单词，操作为 insert word、search word 或 startsWith prefix。对每个 search 或 startsWith 操作，按输入顺序输出一行小写 true 或 false。insert 操作不输出任何内容。如果没有查询操作，输出为空。

## 约束

0 <= q <= 10000。每个单词或前缀都是长度为 1 到 100 的非空 token，仅包含小写英文字母。操作格式正确，且操作名为上述三种之一。

## 示例

**输入**

```text
5
insert apple
search apple
search app
startsWith app
startsWith apply
```

**输出**

```text
true
false
true
false
```

[tests/03.in](tests/03.in) · [tests/03.out](tests/03.out)
