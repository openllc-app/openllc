# 从产品到第一笔收款

[比较 Stripe 和 Paddle，按订单金额与笔数调整费用示例](https://openllc.app/answers/stripe-vs-paddle/#fees)

先选一款已有客户的产品。用一笔订单说明销售方、购买人、交付内容和结算账户之间的关系。整理资料时无需公开客户姓名、付款凭据或银行账号。

## 决定注册前先核对

- [Stripe 支持地区](https://stripe.com/global)列的是渠道覆盖范围。再查[美国账户要求](https://support.stripe.com/questions/requirements-for-having-a-us-stripe-account?locale=en-US)和[受限业务清单](https://stripe.com/legal/restricted-businesses)，核实申请人、实际经营地点与产品。美国客户或美国公司都不保证能够开通。
- 如果主要经营地与开户地区不同，先比对[跨地区开户要求](https://support.stripe.com/questions/requirements-to-open-a-stripe-account-in-another-country?locale=en-US)。地址、业务或结算银行有疑问时，把实际情况交给渠道确认，再决定是否花钱设立公司。

## 准备企业账户

以 Mercury 为例，核实公司登记地、现有或计划中的美国业务、实际经营地址、受益人资料和限制地区。准备成立文件、EIN 证明、身份证明和[英文业务简介](https://openllc.app/answers/business/#write)。代理地址不能替代实际经营地址。等待 EIN 时可否申请，与最终需要哪些证明分开核对。

[逐项核对 Mercury 资格与证明](https://openllc.app/answers/mercury/) · [中国住址和地址证明](https://openllc.app/answers/mercury-address/) · [银行要求补件](https://openllc.app/answers/supplement/)

## 付款、结算和银行到账

1. 用未登录的浏览器打开产品页。参照 [SaaS 订阅页示例](https://openllc.app/answers/stripe-website/)走一遍购买和取消流程。按 [Stripe 网站检查清单](https://docs.stripe.com/get-started/checklist/website)核对交付、币种、收费周期、客服、取消和退款入口。
2. 区分测试和正式环境。正式付款成功后，在对应产品下记录订单号、支付标识与原币金额。不要用测试订单代替首笔真实收入。
3. 按[结算批次](https://openllc.app/answers/first/#batch)核对退款、手续费和银行实收。保留未核实差异。继续查看[资金往来示例](./funds-and-ops.md)。

## 根据款项去向排查

- 已经有两款产品，准备接入同一个账户。先核对[实际销售方和银行卡账单名称](https://openllc.app/answers/stripe-accounts/)。
- 客户付款成功，商家的银行账户却没收到钱。先查[结算状态与银行追踪号](https://openllc.app/answers/stripe-payout/)。
- 商家发起退款，客户的卡上却没多一笔入账。先查[原扣款是否撤销和退款参考号](https://openllc.app/answers/stripe-refund/)。
