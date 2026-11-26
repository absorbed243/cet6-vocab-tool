# 发版流程（每次更新都走这套）

## 一句话

改完 skill → `python scripts/push_version.py --version X.Y.Z --msg "标题" --note "说明"` → 完事。

## 版本号怎么定（语义化版本）

| 改动类型 | 版本位 | 例子 |
|---|---|---|
| 契约/踩坑记录补充、措辞修正 | 修订号 +1 | 0.1.1 → 0.1.2 |
| 新增 references 章节、新增流程步骤 | 次版本 +1 | 0.1.2 → 0.2.0 |
| 重构 skill 结构、改触发范围 | 主版本 +1 | 0.2.0 → 1.0.0 |

## 脚本干了什么

1. 把 `SKILL.md` frontmatter 的 `version:` 改掉
2. 在 `CHANGELOG.md`、`VERSION.md` 顶部插入本版本条目
3. 把整个 skill 目录（排除 `.git`）作为**一次提交**上传到 GitHub
4. 打 tag `vX.Y.Z`

## 为什么不用 git push

本机 `github.com` 的 git 端口连不上（TLS 被中断，`schannel` / `openssl` 都报 `unexpected eof`），
且 `~/.gitconfig` 里有 `url.https://ghproxy.net/...insteadof=https://github.com/` 重写，
push 会走到只读代理。**但 `api.github.com` 是通的**，所以改走 Git Data API（blobs → tree → commit → ref）。

## 前置条件（只做一次，已完成）

```bash
gh auth login --web --hostname github.com --git-protocol https --scopes repo
```

令牌存在 Windows 凭据管理器（keyring），脚本用 `gh auth token` 取，不需要手填 PAT。

## 本地 skill 目录与仓库的关系

- 本地：`C:\Users\pyj\.workbuddy\skills\cet6-vocab-tool\` —— 永远是**当前最新版**，更新即覆盖
- 仓库：`https://github.com/absorbed243/cet6-vocab-tool` —— 每个版本一个 commit + 一个 tag
- 想回看某版本：`gh api repos/absorbed243/cet6-vocab-tool/contents/SKILL.md?ref=v0.1.0 --jq .content | base64 -d`
