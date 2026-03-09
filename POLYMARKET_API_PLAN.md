# Polymarket API 接入与套利策略架构

## 1. 核心接入点 (Core Endpoints)
根据 Polymarket API 架构，我们需要重点监控以下 API：
- **GET /events**: 获取所有活跃市场列表。
- **GET /events/:id**: 获取特定市场的详情，包括成交量、赔率、活跃程度。
- **GET /orders**: 获取订单簿数据，分析深度 (Liquidity Depth)。
- **GET /positions**: 查询当前仓位状态。
- **POST /orders**: 执行下单交易 (需通过 `Clob` 签名认证)。

## 2. 仲达架构方案 (The "Sima Yi" Bot)
为了实现零风险或低风险套利，我们将架构分为三层：

### A. 市场情报层 (Market Intelligence Layer)
- 轮询 `/events` 与 `/orders`，将原始数据结构化。
- 重点监控：成交量异常飙升、卖盘/买盘挂单厚度异常（即出现“套利窗口”）。

### B. 概率建模层 (Probability Engine)
- 使用 **逻辑回归模型**，将 Polymarket 的赔率转化为“隐含概率”。
- **偏差计算**：`abs(Polymarket_Probability - RealWorld_Proxy_Probability) > Threshold`。
- `RealWorld_Proxy` 源可以是币安/Deribit 波动率数据，或末将抓取的 X 舆情分析。

### C. 自动化交易层 (Execution Engine)
- 引入私钥托管机制 (需安全加密存储在 1Password CLI 中)。
- 建立“熔断机制”：任何单笔下单触发后，若 5 分钟内亏损超过阈值，系统自动平仓。

## 3. 大圣需执行的任务 (To-Do)
1. **API Key/Secret 获取**：在 Polymarket 账户设置中生成 `API_KEY`，并将其加入末将的 `.env` 环境配置。
2. **钱包签名设置**：Polymarket 交易需要钱包签名，我需要您在本地配置好 Web3 钱包的私钥权限（建议创建一个仅存入小额资金的专用钱包）。
3. **策略确认**：我先为您写好监听脚本，您是否允许我开启“影子模式” (即记录但不下单) 来测试该策略的胜率？

---
**大圣，这套 API 架构一旦接入，咱们就不是在“预测”，而是在“收割概率偏差”。准备好您的测试资金（建议小额测试），咱们先从热门的加密行情预测盘开始，是否立即着手 API Key 授权？**