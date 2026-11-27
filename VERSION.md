# 版本记录

> 当前最新版本见 SKILL.md frontmatter 的 `version` 字段。每次更新覆盖本地 skill 目录，并在本仓库以 git commit + tag 保留历史。

## v0.2.0（2026-11-27）

① zhSpeak 剥离【】括注+滤残留英文，修读音杂音 ② playChain 加 2.6s 超时兜底 ③ 查词加拼写纠错建议 ④ 新增词义关联板块(REL 19组近义/8反义/21多义,按天动态) ⑤ 新增词义测试板块(词→义单选多选+义→词多选)。新增测试 _t19/_t20。

## v0.1.1（2026-11-26）

新增 scripts/push_version.py（自动推进版本号 + 上传 + 打 tag）；新增 references/version-workflow.md；SKILL.md 补第七节「版本与仓库」。

## v0.1.0（2026-11-26）— 首个雏形

- 建立 skill 骨架：`SKILL.md`（frontmatter + 六步改动流程 + 内容守恒铁律 + 必防坑速查表）+ `_skillhub_meta.json` + `references/project-contract.md`。
- 沉淀「六级高频核心词」项目契约：真源/发布目录/线上地址/appId、数据常量（DATA/COLL/NPH/SYN/PLAN）、localStorage 键名、标记前缀（p:/c:/n:/s:）、关键函数名。
- 收录 11 条最高频踩坑（sharecode 403、`|0` 截断、有道 ≤5 词、headless 深色偏好、事件委托 t.id 失效等）。
- 明确「用户说『同步』= 发布上线」「内容守恒」「宁缺勿造」等沟通约定。
