---
revision: "2026-12-17.1"
short: "核对第一笔收款"
scope: "Stripe · 以当前账户页面为准"
---

# 支付渠道已经开通，第一笔款怎样核对？

按产品找到真实客户付款记录，分别核对客户支付、退款和渠道结算。

## 找对应订单 <!-- order -->

核实当前为正式环境，订单和支付记录对应同一产品，交易状态确已成功。记下订单号、支付标识、日期、币种和金额。授权中、失败、退款及争议单独标记，不能用一张结账成功页面截图代替实际支付记录。

## 查看结算批次 <!-- batch -->

在 Stripe 查找到账对应的 Payout，按批次核对其包含的交易与手续费。自动结算可用结算对账报告。手动结算通常需要结合余额报告自行匹配，不能假设一笔转账只对应一张订单。

## 参考来源 <!-- sources -->

- [Stripe · 结算批次对账报告](https://docs.stripe.com/reports/payout-reconciliation)
- [Stripe · 账户设置与业务验证](https://docs.stripe.com/get-started/account/set-up)
