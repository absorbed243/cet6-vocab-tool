# cet6-vocab-tool

维护「六级高频核心词」单文件背词/查词工具（PWA）的 WorkBuddy skill。

## 这是什么

一个 AI 维护助手 skill，用于持续维护「六级高频核心词」这个六级背词工具。工具本身是一个**单文件、离线可用的 PWA**，本 skill 沉淀了它的全部项目契约、改动流程、踩坑记录，让未来的每一次改动不再重复踩坑。

## 目录结构

```
cet6-vocab-tool/
├── SKILL.md                     # skill 主文件（frontmatter + 改动流程 + 铁律 + 踩坑速查）
├── _skillhub_meta.json          # 本地识别元数据
├── references/
│   └── project-contract.md      # 项目契约精简版（路径/常量/键名/函数速查）
├── VERSION.md                   # 版本号 + 每个版本改动清单
├── CHANGELOG.md                 # 变更日志
└── README.md                    # 本文件
```

## 被维护的工具

| 项 | 值 |
|---|---|
| 线上地址 | `https://cet6-vocab-51282.app.workbuddy.host/?sharecode=QBS3LAD7UX` |
| appId | `wbapp_zPksVhGyY4mgfxMohukwB0` |
| 真源（唯一改动点） | `C:\Users\pyj\Desktop\六级高频核心词.html` |
| 发布目录 | `D:\2026-11-16-13-06-29\cet6-web\` |

## 版本管理约定

- **本地 skill 目录**：始终是「当前最新版」，更新时**覆盖原文件**（不保留多份）。
- **本仓库**：每个版本以 **git 提交历史 + tag（vX.Y.Z）** 保留；`VERSION.md` / `CHANGELOG.md` 记录每个版本号对应的改动清单。
- 版本号遵循 [语义化版本](https://semver.org/)：主版本.次版本.修订号（如 v0.1.0）。

## 触发词

六级、核心词、背单词、词表、六级高频、同义替换、高级搭配、作文短语、单词计划、发布上线。
