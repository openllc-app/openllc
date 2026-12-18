---
revision: "2026-12-17.1"
short: "Stripe 与 Paddle 的选择"
scope: "自营数字产品 · 美国 Stripe 标准卡价与 Paddle Checkout 公布价示例 · 美元"
---

# 独立开发者卖 SaaS，Stripe 和 Paddle 怎么选？

先确认谁向客户销售软件、谁处理销售税和退款，再看费率。希望用自己的主体直接销售，可先评估 Stripe Payments。希望由平台作为记录商户转售软件，可先评估 Paddle。两边都要核实地区、业务和结算资格。

## 先让一笔真实订单帮你选模式 <!-- seller -->

设想企业客户采购年费软件，要求合同、发票与收款方名称一致。先问采购部门是否接受平台作为转售方。若要求直接向你的公司付款，就先确认该公司能否签约、收款及履行税务责任。个人用户自助订阅则要重点检查结账、账单名称、取消和售后。

> 记录商户（Merchant of Record，MoR）指在交易中承担销售方职责的一方。Stripe 另有 Managed Payments 提供 MoR 服务，适用条件与价格另查。下表只比较普通 Payments 和 Paddle 的转售模式。

## 两种方案，哪些工作还要自己做？ <!-- roles -->

Paddle 作为转售方处理其覆盖交易的销售税和增值税。用普通 Stripe Payments 时，销售方要安排适用的税务登记、计算、申报与缴纳。两种方案下都要交付产品、核对平台结算单，并另外处理自身的记账、所得税和公司维护。

| 要核对的事 | Stripe Payments | Paddle |
| --- | --- | --- |
| 交易销售方 | 你的业务主体 | Paddle 转售 |
| 交易间接税 | 你安排，可另选工具 | 平台处理覆盖的交易 |
| 客户支持 | 自行安排交易与产品支持 | 平台提供买家交易支持，产品仍由你负责 |
| 对账起点 | 付款与结算批次 | 平台交易与结算单 |

## 同样每月收 100 笔，每笔 20 美元，要付多少？ <!-- fees -->

假设交易均成功，以美元结算，客户使用美国境内卡，计费基数合计 2,000 美元。美国 Stripe Payments 按 2.9% 加每笔 0.30 美元，合计 88 美元。另使用按量计价的 Stripe Billing 收订阅费，按订阅额的 0.7% 再计 14 美元。Paddle Checkout 按 5% 加每笔 0.50 美元，合计 150 美元。

> 此例两种订阅方案相差 48 美元。如果每月自行处理额外事务用去 3 小时，按每小时 20 美元估算就是 60 美元。只有确实能省下这些工作时，才把这笔时间成本放进比较。

## 这笔差价没有算进哪些费用？ <!-- limits -->

拿最近一个月的数据，分开统计本地卡、国际卡、不同币种和退款。上例不含国际卡附加费、换汇、税款、额外税务产品、争议、退款、跨境结算和自定义费率。核实实际计费基数和订单币种后再比。Paddle 对低于 10 美元的产品建议另行询价。

## 付注册费或切换渠道之前，先做一轮核验 <!-- trial -->

分别核实主体所在地、实际运营地、产品限制、身份与网站审核、可用结算银行和周期。把产品网址、目标市场及真实主体提交给拟使用的平台确认。用沙盒演练订阅、取消、退款与续费失败，确认能导出对账数据。已有订阅时先确认合同和支付方式能否迁移，切换前防止重复扣费。

> 向平台问「我的销售主体在 ___，团队实际在 ___，向 ___ 的用户卖 ___。能否用现有主体申请并结算至 ___ 的同名账户？收据上显示谁，取消与退款分别由谁处理？」

## 参考来源 <!-- sources -->

- [Stripe · 美国卡支付与订阅计费](https://stripe.com/pricing)
- [Paddle · Checkout 定价与服务范围](https://www.paddle.com/pricing)
- [Paddle · 转售模式与交易税](https://www.paddle.com/help/start/intro-to-paddle/how-paddle-is-able-to-take-on-your-vat-and-tax-responsibilities)
- [Paddle · 地区限制](https://www.paddle.com/help/start/intro-to-paddle/which-countries-are-supported-by-paddle)
- [Paddle · 账户申请审核](https://www.paddle.com/help/start/account-verification/what-is-account-verification)
- [Stripe · Managed Payments 与普通支付的职责区别](https://docs.stripe.com/payments/managed-payments)
- [Stripe · 支持地区](https://stripe.com/global)
- [Stripe · 禁止和受限业务](https://stripe.com/legal/restricted-businesses)
