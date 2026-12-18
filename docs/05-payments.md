# 05 · 接入 Stripe，核实第一笔付款

在这里把收款拆成三件事。支付渠道是否愿意为你处理这项业务，客户能否完成付款，以及结算款能否到达你的银行账户。每件事都应有单独的证据。

## 先确认谁把软件卖给客户

使用普通 Stripe Payments，通常由你的业务主体作为销售方。使用 [Paddle 转售模式](https://www.paddle.com/help/start/intro-to-paddle/how-paddle-is-able-to-take-on-your-vat-and-tax-responsibilities)时，先向采购方确认能否接受平台开具的销售凭证。Stripe 也有独立的 [Managed Payments](https://docs.stripe.com/payments/managed-payments) 服务，比较时分开核对。

例如每月 100 笔订阅，每笔 20 美元，假设都是美国境内卡、无换汇退款。按 [Stripe 美国公布价](https://stripe.com/pricing)测算，标准支付费为 88 美元，按量订阅计费再加 14 美元。按 [Paddle Checkout 公布价](https://www.paddle.com/pricing)测算为 150 美元。以上仅比较所列费用，另查税务分工、地区限制和实际报价。[改用其他订单金额和笔数试算](https://openllc.app/answers/stripe-vs-paddle/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=decision_stripe_vs_paddle)。

## 开通前先核实账户地区

依据 [Stripe 的美国账户说明](https://support.stripe.com/questions/requirements-for-having-a-us-stripe-account?locale=en-US)，用已注册的企业申请美国账户时要核实美国登记信息和主要业务实际开展地点。若拟开户地区和主要经营地区不同，应再对照[跨地区条件](https://support.stripe.com/questions/requirements-to-open-a-stripe-account-in-another-country?locale=en-US)，核实当地实体、税号、实际地址、电话、证件、网站与结算银行要求。

[Stripe 账户设置文档](https://docs.stripe.com/get-started/account/set-up)指出，正式激活后不能直接更改业务所属国家。在激活前确认地区，避免后续需要重新申请。

## 用无痕窗口做一次客户检查

根据 [Stripe 网站检查清单](https://docs.stripe.com/get-started/checklist/website)，从产品首页开始，不依赖自己的管理员权限。

- [ ] 客户能看懂产品功能、付费后得到什么、多久能使用。
- [ ] 价格明确标出币种、每次扣费金额、周期和试用结束条件。
- [ ] 用户能找到取消订阅、退款、隐私说明及真实可用的客服联系方式。
- [ ] 品牌、实际销售方和账单描述之间的关系可以解释。
- [ ] 产品内容已对照[禁止与受限业务](https://stripe.com/legal/restricted-businesses)核实，必要时先取得渠道答复。

如果一家公司经营两款产品，给每个产品单独留存网址、定价、交付及退款规则。提交公司层面的业务介绍时，明确说明本次收款覆盖哪些产品。

订阅产品可按[定价、取消与退款示例](https://openllc.app/answers/stripe-website/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=case_stripe_website)走一遍客户流程。多个产品另查[销售主体、品牌和账户如何对应](https://openllc.app/answers/stripe-accounts/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=case_stripe_accounts)及 [Stripe 多账户说明](https://docs.stripe.com/get-started/account/multiple-accounts)。

## 如何记录第一笔真实交易

| 里程碑 | 需要的证据 | 常见误判 |
| --- | --- | --- |
| 测试结账跑通 | 沙盒支付、失败提示和退款测试 | 将测试交易计入实际收入 |
| 正式账户可用 | 正式后台中的收款和结算状态、待补事项 | 只看到 API 密钥就认为已开通全部功能 |
| 客户实际支付成功 | 正式订单和对应的支付记录、状态、币种及金额 | 只看客户浏览器的成功跳转 |
| 渠道发出结算 | Payout 编号、净额和预计到账日期 | 把一笔结算直接等同于一个订单 |
| 银行收到款项 | 银行入账行与该批次的对应关系 | 又增加一笔销售收入 |

如果客户已付款而银行还没有入账，先查款项是否仍在支付平台余额中、是否已生成结算、是否有退款或限制通知。保留原订单，不要要求客户为同一笔成功交易再次付款。

**完成标志**是能从真实订单追溯到银行入账，或能说清当前停在哪一步、由谁跟进。

## 没到账，先确认谁在等钱

- **商家在等银行入账**。找到 Payout 批次，按净额和预计到账日查流水。需要银行追查时，查看 [Stripe 的 Trace ID 说明](https://docs.stripe.com/payouts/trace-id)和[结算状态排查步骤](https://openllc.app/answers/stripe-payout/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=case_stripe_payout)。
- **客户在等银行卡退款**。查原扣款是否已经撤销，再看退款详情里有没有 ARN 等银行参考号。参见 [Stripe 退款说明](https://docs.stripe.com/refunds)和[给客户的回复示例](https://openllc.app/answers/stripe-refund/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=case_stripe_refund)。

## 在线继续

[查看美国账户申请条件](https://openllc.app/answers/stripe/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=05_payments_guide) · [按现有收款情况生成清单](https://openllc.app/start/pay/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=05_payments_action)

[← 企业开户](04-banking.md) · [目录](README.md) · [下一章 · 记账与对账 →](06-books.md)

## 本章问答

- [核对美国 Stripe 申请条件](answers/stripe.md)
- [准备网站审核](answers/stripe-website.md)
- [多产品与账户安排](answers/stripe-accounts.md)
- [核对第一笔收款](answers/first.md)
- [追踪未到账的结算款](answers/stripe-payout.md)
- [核对退款进度](answers/stripe-refund.md)
