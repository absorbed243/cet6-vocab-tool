# 项目契约精简版（快速查阅）

> 完整版见 `D:\2026-11-16-13-06-29\.workbuddy\memory\六级高频核心词_项目总结.md`

## 关键路径与标识
- 真源：`C:\Users\pyj\Desktop\六级高频核心词.html`
- 发布目录：`D:\2026-11-16-13-06-29\cet6-web\`
- 线上：`https://cet6-vocab-51282.app.workbuddy.host/?sharecode=QBS3LAD7UX`
- appId `wbapp_zPksVhGyY4mgfxMohukwB0` / resourceId `wbcs_yUNMxo6a0SXMB2b4OTvekR`
- 测试：`.dbg/cet6-tests/`（`_tN.cjs`，Node 22 CDP，无依赖）

## 数据常量（真源 JS 内）
- `DATA` 806 词 · `COLL` 48 搭配 · `NPH` 144 词组 · `SYN` 20 组同义替换 · `PLAN` 16 天计划

## localStorage 键
- `cet6_words_v2` 单词标记 · `cet6_dhist_v1` 历史 · `cet6_custom_v1` 生词
- `cet6_dir_open_v1` 目录 · `cet6_theme_v1` 主题 · `cet6_tips_v1` 提示
- `cet6_coll_anchor_v1` / `cet6_nph_anchor_v1` 锚点 · `cet6_last_mark_v1` 续背位置

## 标记前缀
`marks[key] = {m,t,f,u}`：无前缀=单词、`p:`=短语、`c:`=搭配、`n:`=词组、`s:`=替换组
`packMarks()` 只遍历 `DATA`，故 `c:/n:/s:` 不传云端。

## 关键函数
`pcardHTML` 短语卡 · `memBucket` 染色 · `splitPos` 拆词性 · `wheadHTML` 目录 · `setDir`/`anchorScroll`/`topOffset` 定位 · `viewProgress`/`paintDock`/`fillDockPanel` 进度 · `synHTML` 导图 · `dayFullDone` 闸门

## 发布校验
带 `?sharecode=` 请求线上 → md5 与本地 index.html 一致 → `__BUILD__` 残留 0。
不带码 curl 返回 403 是正常的（不是发布失败）。
