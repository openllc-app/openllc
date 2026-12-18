# OpenLLC

**出海开公司，每一步都心里有数。**

面向中国独立开发者、数字游民和一人公司的美国 LLC 自助手册。以非美国居民在怀俄明州（Wyoming）新设普通单人 LLC 为主线，从判断是否需要公司开始，一直写到开户、收款、资金回国、年度维护和退出。

[从头阅读](docs/README.md)　·　[下载手册 ZIP](https://github.com/openllc-app/openllc/archive/refs/heads/main.zip)　·　[复制办理清单](docs/checklists.md)　·　[在线知识库](https://openllc.app/guides/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_guides)

## 从手册到自己的办理清单

想按自己的情况逐项核对？选择起点，回答几个问题，就能在浏览器里生成个人行动方案。**无需注册**，可以跳过不确定的问题。

[已有产品，先评估收款](https://openllc.app/start/pay/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_pay)　·　[准备注册美国公司](https://openllc.app/start/register/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_register)　·　[已有公司，继续办理](https://openllc.app/start/existing/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_existing)

需要持续管理公司，可以[进入工作台](https://app.openllc.app/)。也可以[先了解免费方案和工作台的区别](https://openllc.app/workbench/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_workbench)。上述链接只标记公开来源和入口，不会传入你的公司资料或本地表格。

## 你现在办到哪一步了？

| 你的情况 | 先看这一页 | 看完能做什么 |
| --- | --- | --- |
| 产品已经有收入，想接 Stripe | [先判断是否需要公司](docs/01-start.md) | 分清客户、签约方、经营地和结算账户，列出要问渠道的问题 |
| 决定自己注册，需要算清花费 | [Wyoming 自主注册](docs/02-wyoming.md) | 查名、核对代理与地址、拆分报价、保存登记结果 |
| 公司成立了，还没有美国税号 | [EIN 与 SS-4](docs/03-ein.md) | 选择申请方式，核对表格版本，跟进已交申请 |
| 银行开户卡在地址或证明文件 | [企业开户与补件](docs/04-banking.md) | 对照 Mercury 的要求整理证明，写清真实业务 |
| 已有美国公司，准备收第一笔款 | [Stripe 接入](docs/05-payments.md) | 检查网站、账户资格和正式交易状态 |
| 银行到账比订单金额少 | [记账与对账](docs/06-books.md) | 找出退款、费用、结算批次和跨月差异 |
| 想把资金汇回境内个人账户 | [公司与个人之间的资金往来](docs/07-funds.md) | 分开核对付款依据、可选香港账户、境内入账与结汇 |
| 公司暂时没有收入，担心漏报 | [年度合规](docs/08-annual.md) | 分开检查州年报、Form 5472 与 BOI |
| 准备停止经营 | [退出与归档](docs/09-exit.md) | 安排客户、账户、公司登记与最后一期申报 |

遇到英文缩写时查[中英文术语表](docs/glossary.md)。准备提交、付款或申报前，打开[官方来源索引](docs/sources.md)核对适用版本。

## 已有收入，今天先做什么？

假设你在中国开发一款面向美国客户的订阅工具。有人愿意付费，你想用美国 Stripe 账户收款。先花几分钟回答三个问题。

1. **谁在销售？** 找一张订单，写下合同销售方、客户看到的品牌，以及希望接收结算款的账户持有人。
2. **业务实际在哪里开展？** 写下你的居住地、日常办公地点和客户所在地。把能证明每项事实的材料列在旁边。
3. **哪个条件还不确定？** 对照 [Stripe 美国账户要求](https://support.stripe.com/questions/requirements-for-having-a-us-stripe-account?locale=en-US) 和[跨地区开户要求](https://support.stripe.com/questions/requirements-to-open-a-stripe-account-in-another-country?locale=en-US)。如果只有注册代理地址，先确认渠道是否接受你的实际安排，再决定是否付注册费。

可以直接复制[一页业务概况](docs/checklists.md)，也可以[在线生成个人行动方案](https://openllc.app/start/pay/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_example)。成立 LLC 不保证银行开户或支付审核通过。

## 离线阅读

下载 ZIP 并解压，双击根目录的 `openllc-handbook.html`。无需安装依赖或登录账户，支持浏览器查找和打印为 PDF。也可以直接在 GitHub 阅读 `docs/` 中的 Markdown。

| | 本仓库 | [OpenLLC Cloud](https://openllc.app/?utm_source=github&utm_medium=referral&utm_campaign=llc_handbook&utm_content=readme_cloud) |
| --- | --- | --- |
| 适合做什么 | 查阅流程、打印手册、复制空白核对表、提交勘误 | 搜索知识库、生成行动方案、跟踪任务、管理公司资料 |
| 数据放在哪里 | 离线手册没有输入框和后台，不自动保存进度。你填写的副本由你保管 | 游客方案保存在当前浏览器，登录后可使用云端功能。详见[服务与数据说明](https://openllc.app/service/) |
| 怎样更新 | 重新下载，或更新本地 Git 仓库 | [查看更新与勘误](https://openllc.app/updates/) |

**不要在公开仓库填写真实资料。** 请将核对表复制到仓库外的私人目录。不要将证件、税号、银行卡资料、验证码或真实申请回执提交到 Git、Issue 或 PR。

## 勘误与适用范围

开源手册与官网知识库分别维护，更新时间可能不同。提交到本仓库的修订只更新开源版。涉及费用、期限和申请条件时，请核对经办机构的最新说明。

最近核对日期为 **2026 年 12 月 17 日**。欢迎按[贡献说明](CONTRIBUTING.md)提交官方页面变化、表格修订和流程卡点。涉及个人资料的问题请通过[私密支持入口](https://app.openllc.app/support)联系，或写信至 [hello@openllc.app](mailto:hello@openllc.app)。

本手册提供一般性信息和材料整理方法。多人持有、公司税务分类选择、美国雇员或库存、涉及多个州、收到税务通知等情形需要另行判断。具体法律、税务、外汇及开户问题，请向对应机构或具备相应资质的专业人士确认。

[MIT 许可证](LICENSE) · 政府表格和第三方资料按各自发布方的条款使用。
