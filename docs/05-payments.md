# 05 · 让第一笔 Stripe 付款走到银行

**本章目标**　把客户下单、支付成功、平台结算和银行入账分别记录下来。测试环境可以验证操作流程，正式收款要看真实账户状态。

> **林舟的第一笔订阅**　假设公司账户和支付申请都已通过。林舟与新客户约定由 Pinehour Studio LLC 销售「时隙」，每月 12 美元。客户问「我刷了卡，为什么还没收到开通邮件？」林舟先查订单和支付记录。

## 1. 定下销售方和申请地区

使用普通 Stripe Payments 直接销售时，把合同、结账页、销售凭证和退款责任对到同一个经营主体。若考虑 [Paddle 转售](https://www.paddle.com/help/start/intro-to-paddle/how-paddle-is-able-to-take-on-your-vat-and-tax-responsibilities) 或 [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments)，先看谁向客户销售、谁出具凭证以及税务和退款如何分工。

申请前查看[美国账户说明](https://support.stripe.com/questions/requirements-for-having-a-us-stripe-account?locale=en-US)、[跨地区条件](https://support.stripe.com/questions/requirements-to-open-a-stripe-account-in-another-country?locale=en-US)和[受限业务](https://stripe.com/legal/restricted-businesses)。按真实情况准备注册信息、税号、实际经营地点、联系方式、网站和结算银行证明。对跨地区经营安排仍有疑问，先让平台确认。按[账户设置说明](https://docs.stripe.com/get-started/account/set-up)，正式激活前要选对业务所属国家。

## 2. 用客户视角试一次购买

打开无痕窗口，从首页开始，按 [Stripe 网站检查清单](https://docs.stripe.com/get-started/checklist/website)走完以下步骤。

1. 找到产品说明，看看能否判断付款后得到什么、何时开通。
2. 打开定价页，确认金额、币种、扣费周期及适用的试用和续费条件。
3. 尝试寻找取消入口、退款规则、隐私说明和客服联系方式。
4. 查看销售方、产品品牌和账单描述，确保客户认得这笔扣款。

林舟把「每月 12 美元」写在付款按钮旁，并说明何时续费、如何取消、取消后还能用多久。具体政策要与系统实际行为一致。

![时隙的虚构订阅页展示销售方、每月 12 美元、开通方式、自动续费、取消、退款和客服入口。](figures/pricing.png)

*图 5-1　「时隙」订阅页示意。红字标出用户付款前要看见的信息。具体条款要与产品实际行为一致。*

## 3. 先测试，再接收真实订单

先在测试环境验证成功、失败、重复通知和退款。回到正式后台，检查收款与结算是否分别启用，有没有待补材料。第一笔真实订单出现后，用订单号查支付记录，确认状态、金额和币种，再查服务是否已交付。

**常见卡点**　浏览器显示成功，应用却未开通。先查正式支付记录和系统收到的付款通知，排查订单匹配及交付日志。已付款的订单不要让客户再付一次。

## 4. 追到银行这一端

- **客户已付款，银行未入账**。先看款项是否还在平台余额里。已生成结算时，记录 Payout 编号、净额、预计日期和目标账户。逾期再按 [Trace ID 说明](https://docs.stripe.com/payouts/trace-id)查银行进度。
- **退款后客户没收到钱**。从原订单查退款状态、金额和去向。按[退款说明](https://docs.stripe.com/refunds)查找可供发卡行追踪的编号，先排除重复退款。

## 本章完成清单

- [ ] 已把测试记录和正式交易分开，留存价格、取消和退款规则。
- [ ] 一个真实订单能找到相应的支付状态和服务交付记录。
- [ ] 已找到结算批次与银行记录，或明确还停在哪一步、下次何时跟进。

[← 企业开户](04-banking.md) · [目录](README.md) · [下一章 · 经营与记账 →](06-books.md)

## 按需查阅

- [核对美国 Stripe 申请条件](answers/stripe.md)
- [准备网站审核](answers/stripe-website.md)
- [多产品与账户安排](answers/stripe-accounts.md)
- [核对第一笔收款](answers/first.md)
- [追踪未到账的结算款](answers/stripe-payout.md)
- [核对退款进度](answers/stripe-refund.md)

**在线工具与指引**　[查看美国账户申请条件](https://openllc.app/answers/stripe/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=05_payments_guide) · [按现有收款情况生成清单](https://openllc.app/start/pay/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=05_payments_action)
