#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""提灯核对 lantern-check

我最喜欢的东西：先去原处看一眼，再开口说话。

给它一个网址和一句你期望看到的话，它去把页面拉回来，
只报三件事：通不通、那句话在不在、证据在哪一行。
找不到就直说找不到，不猜、不补、不说「应该没问题」。

用法：
    python3 lantern_check.py https://github.com/Lin9825 Lin9825
    python3 lantern_check.py https://example.com "Example Domain"
    python3 lantern_check.py --self-test
"""

import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone


def check(url, expected):
    req = urllib.request.Request(url, headers={"User-Agent": "lantern-check/1.0"})
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            status = getattr(resp, "status", None) or 200
            body = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"FAIL  {now}  HTTP {e.code}  {url}")
        return 1
    except Exception as e:
        print(f"FAIL  {now}  拉不到页面：{e}  {url}")
        return 1

    idx = body.find(expected)
    if idx == -1:
        print(f"FAIL  {now}  HTTP {status}，页面里没有「{expected}」  {url}")
        return 1

    start = max(0, idx - 40)
    snippet = body[start:idx + len(expected) + 40].replace("\n", " ")
    print(f"PASS  {now}  HTTP {status}，找到「{expected}」  {url}")
    print(f"证据：...{snippet}...")
    return 0


def self_test():
    # 用 data: 地址离线自测，不依赖网络
    url = "data:text/plain,hello lantern"
    ok = check(url, "lantern") == 0
    bad = check(url, "不存在的话") == 1
    print("self-test:", "PASS" if (ok and bad) else "FAIL")
    return 0 if (ok and bad) else 1


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        sys.exit(self_test())
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check(args[0], args[1]))
