---
name: cet6-vocab-tool
version: 0.2.0
display_name: 六级高频核心词工具维护
display_name_en: CET-6 Core Vocabulary Tool Maintenance
description: 维护「六级高频核心词」单文件背词/查词工具（PWA）的技能。覆盖词表数据、计划、发音、词族/短语/搭配/词组、同义替换导图、跨设备云同步、PWA 发布全链路。改这个工具前必须先加载本技能，读取项目契约与踩坑记录，避免重复犯错（如：sharecode 鉴权、|0 位运算截断、有道 dictvoice ≤5 词、headless 深色偏好、事件委托 t.id 失效等）。触发词：六级、核心词、背单词、词表、六级高频、cet6、同义替换、高级搭配、作文短语、单词计划、发布上线。
description_zh: 维护「六级高频核心词」单文件背词/查词工具（PWA）的技能。涵盖词表数据、学习计划、美英发音、词族/短语/搭配/词组、同义替换思维导图、跨设备云端同步、PWA 发布全流程。改这个工具前必须先加载本技能，读取项目契约与踩坑记录，避免重复犯错。触发词：六级、核心词、背单词、词表、六级高频、同义替换、高级搭配、作文短语、单词计划、发布上线。
agent_created: true
---

# 六级高频核心词工具维护（cet6-vocab-tool）

> 维护「六级高频核心词」这个单文件 PWA 工具的统一入口。**任何改动前必须先加载本技能**，读完项目契约与踩坑记录再动手。

## 一、先读这份契约（强制）

项目全景总结在项目内记忆文件：
`D:\2026-11-16-13-06-29\.workbuddy\memory\六级高频核心词_项目总结.md`

以及按日的详细日志：
- `D:\2026-11-16-13-06-29\.workbuddy\memory\2026-11-16.md`（语法导图，属另一条线）
- `D:\2026-11-16-13-06-29\.workbuddy\memory\2026-11-25.md`（词表 v1/v2、手机版、云同步、悬停查词）
- `D:\2026-11-16-13-06-29\.workbuddy\memory\2026-11-26.md`（查词页、搭配、词组、仪表盘、夜间主题、发音、扫码、八项改动）

**核心事实（速查）**：
- 真源唯一改动点：`C:\Users\pyj\Desktop\六级高频核心词.html`（单文件，约 769KB）
- 发布目录：`D:\2026-11-16-13-06-29\cet6-web\`
- 线上：`https://cet6-vocab-51282.app.workbuddy.host/?sharecode=QBS3LAD7UX`（appId `wbapp_zPksVhGyY4mgfxMohukwB0`）
- 发布：改桌面源 → `sh cet6-web/sync.sh` → `workbuddy_sites_deploy` 部署同一目录（链接不变）
- 用户说「同步」= 发布上线，不是数据同步

## 二、改动流程（必须按此顺序）

1. **读契约**：先读上面的项目总结 md + 对应日期日志，确认改动点、标记前缀、localStorage 键名。
2. **改桌面源文件**：只改 `C:\Users\pyj\Desktop\六级高频核心词.html`，不要直接改 `cet6-web/index.html`（那是构建产物）。
3. **含正则的脚本必须写 `.py`/`.cjs` 文件**再执行（shell heredoc 会吃反斜杠）。
4. **验证**：测试脚本在 `.dbg/cet6-tests/`，Node 22 内置 WebSocket 直连 CDP，本地 + 线上各跑一遍；UI 改动必须截图复核。
5. **发布**：`sh cet6-web/sync.sh` → `workbuddy_sites_deploy`。
6. **校验**：带 `?sharecode=` 请求线上，md5 与本地 index.html 一致、`__BUILD__` 残留 0。

## 三、内容守恒（用户最高优先级铁律）

- 交付前逐字段核对「源 X 项 → 产物 X 项」，逐条字符串比对，不许抽样。
- 例句、翻译、拆解、真题年份这类「看着像附属」的字段最易整块漏。
- 不许把功能缺失包装成设计取舍。
- 词表数据宁缺勿造：派生存疑的词形、无法核实的真题卷次，宁可不写也不编。

## 四、必防的坑（详见总结 md 第六节，此处列最高频）

| 坑 | 正确做法 |
|---|---|
| 静态资源不带 sharecode 一律 403 | 页面内 fetch/SW/manifest/图标/音频 URL 都拼 `location.search` |
| `x \| 0` 截断 32 位（时间戳） | 用 `+x \|\| 0` |
| 有道 dictvoice 只认 ≤5 词 | 整句走 edge-tts 预生成 mp3（`en-US-AriaNeural`） |
| 有道 jsonapi 无 CORS 头 | 走 JSONP 或代理 |
| headless Chrome 默认 dark 主题 | 测主题显式 `setItem('cet6_theme_v1','light')` |
| 事件委托改选择器后 `t.id` 失效 | 用 `closest('#dirTab')` |
| 目录条全量、卡片 slice(limit) | 点 61+ 要扩 limit 再滚 |
| flex column 子项被压扁 | `flex:0 0 auto` |
| sticky 顶栏遮挡 scrollIntoView | `scroll-margin-top` 或 `topOffset()` |
| 沙箱 job object 连坐杀子进程 | 后台验证放在同一命令内、父进程存活期 |
| 不能杀用户浏览器 | 用独立 `--user-data-dir` 的 Chrome |

## 五、扩展方向（用户已提/可预期）

- 同义替换 `SYN` 扩充组数 / 多级分支。
- 词组/搭配「已背」跨设备同步（需改表结构 + 两个 RPC 函数）。
- 生词本云同步。
- 语法导图那条线（`六级语法思维导图/`，八讲 HTML + index）是独立项目，但可复用同一套「单文件 HTML + CDP 回归」方法论。

## 六、参考文件

- `references/project-contract.md`：项目契约精简版（路径/常量/键名/函数速查）。
- `references/version-workflow.md`：**发版流程**（改完跑 `scripts/push_version.py` 即自动推进版本号 + 上传 + 打 tag）。
- 测试样例见 `.dbg/cet6-tests/_t16.cjs`（最新，覆盖八项改动的断言写法）。

## 七、版本与仓库

- 仓库：`https://github.com/absorbed243/cet6-vocab-tool`（每个版本一个 commit + 一个 tag）。
- 本地 skill 目录始终是最新版，更新即覆盖；历史版本靠仓库的 commit / tag 追溯。
- 发版命令：
  ```bash
  python scripts/push_version.py --version 0.1.2 --msg "标题" --note "改了什么"
  ```
- 注意：本机 `git push` 到 github.com 不通（TLS 中断 + ghproxy 重写），脚本走 `api.github.com` 的 Git Data API，不要改回 push。

