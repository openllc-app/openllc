# 06 · 一笔订单怎样对到银行入账

看到一笔钱，你能否查清它从哪里来、因何发生、属于哪个公司或产品，以及凭证放在哪里？以下是核对资金变化的示例，收入确认与税务归类需要单独判断。

## 用三个编号连起来

假设同一结算批次包含两张美元订单，之后有一笔退款。编号和日期均为虚构。

| 日期 | 事项 | 金额（USD） | 关联编号 |
| --- | --- | ---: | --- |
| 3 月 29 日 | 产品 A 收款 | +60.00 | 订单 A、批次 P |
| 3 月 30 日 | 产品 B 收款 | +40.00 | 订单 B、批次 P |
| 3 月 31 日 | 产品 A 部分退款 | −10.00 | 订单 A、退款 R、批次 P |
| 3 月 31 日 | 渠道费用 | −3.00 | 批次 P |
| 4 月 2 日 | 银行入账 | +87.00 | 批次 P、银行记录 D |

**先算渠道净额，再匹配银行流水。** 这批款项预计结算 60 + 40 − 10 − 3 = 87 美元。4 月入账的 87 美元与 3 月的订单和退款关联，不再作为新的客户付款加入订单合计。

若银行只收到 85 美元，保留 2 美元差异。先检查币种、汇率、付款状态、银行费用、跨批次调整和结算明细，找到依据后再归类。不能为了对平账本就补一笔虚构手续费。

## Stripe 报表怎么选

- 自动结算可参考 [Payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation) 查看批次包含的交易。
- 手动结算通常要对照 [Balance report](https://docs.stripe.com/reports/balance) 和银行记录核实。期初余额、期末余额和未结算款也要列入核对。

不同币种分别对账。换汇时记录两端的币种、金额、日期和汇率依据，不要把港元和美元的数字直接相加。

## 一家公司、多个产品

产品 A 的广告支出 80 美元，两个产品共用主机 30 美元。可以把 30 美元留作公共费用，也可以按有依据的方式分摊。两种记录下公司总支出都应为 110 美元。

另建所有人往来记录。创始人用个人卡垫付州费时，保留付款人与服务对象、收据及后续偿还情况。不要把个人垫付当作销售收入，也不要在偿还时再次记录同一笔原始成本。参阅 [IRS 经营记录说明](https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep)。

## 每月关账前

- [ ] 订单、退款、渠道费用和银行实收能按编号对应。
- [ ] 未达款和差异有原因或跟进人，跨月记录仍可追溯。
- [ ] 按公司、产品和币种复核汇总，公共费用没有重复。
- [ ] 导出当月报表并保存原始凭证，更新[所有人往来表](checklists.md)。

## 在线继续

[核对结算批次与银行实收](https://openllc.app/answers/settle/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=06_books_guide) · [在本机记录收支](https://openllc.app/tools/ledger/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=06_books_action)

[← Stripe 收款](05-payments.md) · [目录](README.md) · [下一章 · 资金回国 →](07-funds.md)

## 本章问答

- [Stripe 与银行对账](answers/settle.md)
- [多产品费用分摊](answers/products.md)
