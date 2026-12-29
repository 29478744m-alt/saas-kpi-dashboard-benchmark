# 实跑验证记录（2026-12-28 晚，第一版）

## 1. 静态服务与页面可达
命令：`python3 -m http.server 8123 --directory app` 后 `curl http://localhost:8123/`
原始输出：`HTTP 200 bytes 8465`；页面内含当月 MRR 原始值 286792.7（grep 命中 2 处）。

## 2. KPI 数字复算（python3 读 assets/kpi-data.json）
原始输出：
```
headline {'mrr': 286792.7, 'churn_rate': 0.0325, 'ltv': 4427.69, 'trial_conversion': 0.2522, 'active_users': 1993}
mrr 286792.7 delta% 16.68
churn_rate 0.0325 delta% -12.4
ltv 4427.69 delta% 20.56
trial_conversion 0.2522 delta% -11.38
selfcheck mrr 286792.7 ltv 4427.69
plans users sum 1993 share sum 1.0
```
自洽：mrr = 1993 × 143.9 = 286792.7；ltv = 143.9 / 0.0325 = 4427.69。套餐用户合计=活跃用户，占比合计=1.0。

## 3. JS 语法与卡片格式化（node）
命令：抽取页面 script 后 `node --check`；node 按页面同一格式化逻辑输出卡片值。
原始输出：
```
external refs: []
JS syntax OK
MRR card $286,793
churn 3.25% LTV $4,428 conv 25.22%
```
无外部网络引用（无 CDN/远程字体），与 rubric Q1/Q2/Q5 对应。

## 4. 未覆盖项（如实记录）
本机无无头浏览器，视觉渲染（V1–V4）与悬停/切换交互（F2/F3）尚未截图验证，
排入 2026-12-30 独立复核时用浏览器实测补齐。

## 5. 第四轮视觉升级后重跑验证（2026-12-28 晚）
命令：`python3 -m http.server 8124 --directory app` 后 `curl http://localhost:8124/`；
抽取页面 script 后 `node --check`；python3 读 assets/kpi-data.json 复算。
原始输出：
```
bytes 19513
external refs: []
mrr 286792.7 delta% 16.68
churn_rate 0.0325 delta% -12.4
ltv 4427.69 delta% 20.56
trial_conversion 0.2522 delta% -11.38
selfcheck mrr 286792.7 ltv 4427.69
plans users 1993 share 1.0
plan mrr [63094, 117585, 106113] sum 286793
churn mean12 4.4 mean6 3.89
JS syntax OK
HTTP 200 bytes 19513
```
结论：升级后 KPI 口径不变（MRR $286,793、流失率 3.25%、LTV $4,428、
试用转付费率 25.22%）；新增套餐 MRR 三段合计与总 MRR 自洽；流失率
均值线 12 月 4.40%、6 月 3.89% 与数据复算一致；零外部引用。
视觉渲染与交互（V5–V9、F5–F7）仍待 12-30 独立复核浏览器实测截图。

## 6. 第五轮困难档复杂度验证（2026-12-28 晚）

```
$ python3 数据自洽+渠道合计+回归+异常复算
channel-sum mismatches: 0
forecast2027-01..03 [274657, 290404, 306151]
churn_rate anomalies ['2026-01', '2026-12']
trial_conversion anomalies ['2026-09', '2026-10', '2026-11']
headline {'mrr': 286792.7, 'churn_rate': 0.0325, 'ltv': 4427.69, 'trial_conversion': 0.2522, 'active_users': 1993}
$ node 逻辑复算 headline/forecast/anomalies/GrowthxPaid
dec 286792.7 0.0325 4428 0.2522
forecast [ 274657, 290404, 306151 ]
anomalies [
  'churn_rate 2026-01',
  'churn_rate 2026-12',
  'trial_conversion 2026-09',
  'trial_conversion 2026-10',
  'trial_conversion 2026-11'
]
GrowthxPaid dec mrr 38290 active 240
$ node --check 提取JS
JS_OK
$ 外部引用检查
external refs: []
$ HTTP 静态服务
HTTP 200 34448 bytes
```

说明：浏览器截图验证未跑（本机无 playwright-core，按约束不装包不联网），排 12-30 独立复核补齐。逻辑层已用 node 直接复算 segment/forecast/anomalies 与 Python 独立复算一致。

## 运行证据
- docs/evidence/run-mobile-20261228.html：2026-12-28 手机自带浏览器打开在线版全页截图（原图 base64 内嵌，连接器只支持 UTF-8 文本推送），KPI 卡、趋势预测、异常清单、环形图、热力表、套餐结构均正常渲染。在线查看：https://29478744m-alt.github.io/saas-kpi-dashboard-benchmark/docs/evidence/run-mobile-20261228.html

## 7. 最终版复验（2026-12-29 上午，交付前收尾）

- app/index.html 最终版 36,241 字节（美学优化轮后），sha256 前 16 位 eb66c3b434db2454。
- 外部引用检查：src/href 外链 0 处，零依赖单文件不变。
- headline 四数由页面 JS 按合成数据实时计算（MRR $286,793、流失率 3.25%、LTV $4,428、试用转付费率 25.22%），与第 6 节双路复算一致，数据文件未改动。
- 公开仓与 Pages 在线版 2026-12-29 上午实查可打开；运行截图已入仓 docs/evidence/，仓自包含。
