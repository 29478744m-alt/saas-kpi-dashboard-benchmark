# SaaS 订阅分析 KPI 总览（ClawHunt #11601 参考成品）

四件交付：docs/01-requirements.md（原始需求）、assets/（合成数据+线框图）、
app/index.html（参考成品）、docs/03-rubric.md（评分标准）；授权见
docs/02-assets-and-license.md。

## 运行
方式一：双击 app/index.html。
方式二：`cd app && python3 -m http.server 8000` 后打开 http://localhost:8000 。
无构建、无外部依赖。验证记录见 docs/04-verification.md。

## 功能（困难档）
三维联动筛选（时间 6/12 月 × 套餐 × 渠道）、月份下钻套餐/渠道明细、
异常标注（偏离区间均值 >1.5 倍总体标准差标红并列清单）、
MRR 线性回归预测未来 3 个月（虚线+95% 置信带）。
筛选与计算口径见页面内展开说明与 docs/01-requirements.md 第五轮。

## English summary
Visual Coding benchmark package (hard): SaaS subscription KPI dashboard.
Four parts in one repo: client brief (docs/01), synthetic assets (assets/),
runnable reference app (app/index.html, zero dependencies, no network),
yes/no rubric (docs/03). Features: 3D linked filters (range x plan x
channel), month drill-down, anomaly flags, MRR regression forecast with
95% CI. All data synthetic, licensed for AI training and rewriting
(docs/02). Run: open app/index.html, or serve app/ statically.
