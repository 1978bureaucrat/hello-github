# hello-github

我的第一个 GitHub 仓库，也是练习 **GitHub 完整协作流程** 的操场。

> 目标：跑通 `建仓库 → 本地改动 → commit → push → 开 Issue → 用 PR 关掉 Issue` 这一整套动作。

## 这个仓库里有什么

| 文件 | 作用 |
|---|---|
| `README.md` | 项目说明书，别人进仓库第一眼看到的东西 |
| `hello.py` | 一个只用标准库的小工具，查询任意 GitHub 用户的公开信息 |
| `.gitignore` | 告诉 Git 哪些文件不要提交（缓存、密钥、虚拟环境） |
| `LICENSE` | MIT 协议，声明别人可以怎么用你的代码 |

## 快速开始

需要 Python 3.9+，不需要安装任何第三方库：

```powershell
python hello.py                  # 默认查我自己
python hello.py torvalds         # 查别人
```

输出示例：

```
用户: 1978bureaucrat
注册: 2023-10-13
公开仓库: 0
关注者: 0
```

## 目录结构

```
hello-github/
├── README.md        # 你正在看的文件
├── hello.py         # 查询 GitHub 用户信息的小工具
├── .gitignore       # 忽略规则
└── LICENSE          # MIT
```

## 我正在学什么

- [x] 创建仓库
- [x] 本地 clone、修改、提交、推送
- [ ] 开一个 Issue 描述需求
- [ ] 新建分支，在分支上完成改动
- [ ] 发 Pull Request，把分支合并回 main
- [ ] 用 `Closes #编号` 让 PR 自动关闭 Issue

## 常用命令

```powershell
git status                      # 看当前改了什么
git add .                       # 暂存所有改动
git commit -m "docs: 补充说明"    # 提交
git push                        # 推到 GitHub
git pull                        # 拉取最新改动
git switch -c feature/xxx       # 新建并切换分支
```

## 更新记录

- **2026-12-12** 仓库初始化：README、`hello.py`、`.gitignore`、MIT LICENSE
- **2026-12-12** 第一次 `push` 成功，补上本节

## License

[MIT](LICENSE)
