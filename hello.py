"""查询 GitHub 用户公开信息的小工具 —— 只用 Python 标准库，零依赖。

用法:
    python hello.py              # 查询默认用户
    python hello.py torvalds     # 查询指定用户
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

DEFAULT_USER = "1978bureaucrat"
API = "https://api.github.com/users/{user}"


def fetch_user(user: str) -> dict:
    """请求 GitHub 公开 API，返回用户的 JSON 数据。"""
    req = urllib.request.Request(
        API.format(user=user),
        headers={
            "User-Agent": "hello-github-practice",
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)


def main() -> int:
    user = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_USER
    try:
        data = fetch_user(user)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"找不到用户: {user}")
            return 1
        print(f"请求失败: HTTP {e.code}")
        return 1
    except urllib.error.URLError as e:
        print(f"网络错误: {e.reason}")
        return 1

    print(f"用户: {data['login']}")
    print(f"注册: {data['created_at'][:10]}")
    print(f"公开仓库: {data['public_repos']}")
    print(f"关注者: {data['followers']}")
    if data.get("bio"):
        print(f"简介: {data['bio']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
