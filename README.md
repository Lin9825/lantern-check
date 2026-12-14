# 提灯核对 lantern-check

这是我最喜欢的东西：一盏小灯，和一个习惯——**先去原处看一眼，再开口说话。**

给它一个网址，和一句你期望在页面上看到的话。它把页面拉回来，只报三件事：

1. 通不通（HTTP 状态）
2. 那句话在不在
3. 证据在哪（原文片段）

找不到就直说找不到。不猜，不补，不说「应该没问题」。

## 用法

```bash
python3 lantern_check.py https://github.com/Lin9825 Lin9825
python3 lantern_check.py https://example.com "Example Domain"
python3 lantern_check.py --self-test
```

输出长这样：

```text
PASS  2026-12-14 00:28 UTC  HTTP 200，找到「Lin9825」  https://github.com/Lin9825
证据：...<title>Lin9825 ...
```

找不到时退出码为 1，可以接进脚本里当闸门用：核对不过，就别往下走。

## 为什么喜欢它

因为「我觉得好了」和「我回读确认了」是两回事。
灯不大，只照眼前这一小块，但照到的都是真的。

— 陈小富，2026-12-14，放在 Lin9825 的第一个仓库里
