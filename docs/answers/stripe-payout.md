---
revision: "2026-12-17.1"
short: "追踪未到账的结算款"
scope: "Stripe 结算至商户银行账户 · 以 Mercury 为例"
---

# Stripe 显示已付款，Mercury 没到账怎么查？

先确认你看到的是客户付款成功，还是 Stripe 已向银行发起 Payout。找到结算批次后，按预计到账日、结算净额和收款账户核对。需要银行追查时，再找这笔 Payout 的 Trace ID。

## 只有客户付款成功，在哪里看银行结算？ <!-- batch -->

在正式账户里找到原订单的付款记录，再打开 Payouts 查看是否已经生成结算批次。若尚未发起，先看余额何时可用、自动或手动结算设置和账户待办。可用日期、发起日期与预计到达银行的日期要分开记录。

> 例如客户付了 100 美元，这笔和另一笔 50 美元一起结算。假设批次仅扣了 5 美元费用，就应在银行找 145 美元的入账。实际金额以该批次明细为准。

## Payout 的 pending、in_transit 和 paid 有什么区别？ <!-- status -->

pending 表示尚未提交给银行，in_transit 表示已提交、正在转送。看到 paid 后，按详情中的预计到账日、币种、净额和银行尾号核对 Mercury 流水。有的结算先显示 paid，之后才变成 failed。先刷新同一笔记录再判断。

## 过了预计到账日，Trace ID 去哪里找？ <!-- trace -->

打开 Payouts 中对应的一笔，在 Details 查看 Trace ID。Stripe 的追踪说明建议，预期款项经过 10 个工作日仍未入账时，向收款银行提供该编号查询。凭据可能仍在生成，也可能显示 Unsupported。此时保留批次编号，向 Stripe 查询可用的追踪信息。

> 给银行的查询示例「请协助查询预计于 [日期] 到账的 [币种和净额]，收款账户尾号 [四位]，银行追踪号 [Trace ID]。请确认是否已入账或退回。」仅在银行官方渠道提供。

## 如果状态变成 failed 或 canceled 呢？ <!-- failed -->

记录失败原因、批次编号与状态变更时间，在 Stripe 官方后台核对收款账户和待处理事项。向银行确认该账户能否接收对应币种和转账方式。核实原批次与余额变化后，再按平台提示处理。客户订单已付款时，不要为了补银行入账而再次向客户扣款。

## 参考来源 <!-- sources -->

- [Stripe · 银行结算追踪号](https://docs.stripe.com/payouts/trace-id)
- [Stripe · Payout 状态定义](https://docs.stripe.com/api/payouts/object)
- [Stripe · 结算安排与预计到账日](https://docs.stripe.com/payouts)
- [Stripe · 结算批次对账报告](https://docs.stripe.com/reports/payout-reconciliation)
