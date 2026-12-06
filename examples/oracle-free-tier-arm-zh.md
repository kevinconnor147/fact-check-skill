# 示例（中文）：甲骨文免费套餐 4 核 24GB

**说法：** 甲骨文免费套餐是 4 核 24GB。

**结论：错误。**

**决定性引用**（Oracle 官方免费套餐文档，一手来源）：

> "To continue using your existing Arm-based instances as an Always Free
> user, before your trial ends, ensure that you have no more than 2 OCPUs
> and 12 GB of memory in total across all the OCI Ampere A1 Compute
> instances in your tenancy."

InfoQ（2026 年 7 月）同样确认：

> "Oracle has reduced the Always Free Ampere A1 Compute allowance on
> Oracle Cloud Infrastructure from 4 OCPUs and 24 GB of RAM to 2 OCPUs
> and 12 GB of RAM."

**这个中文案例值得注意的地方：** 用中文检索，排在前面的全是还在写 "4 核 24G" 的旧教程——比如华为云博客一篇 2026 年 9 月的文章，标题就是"白嫖 4 核 24G 服务器的正确姿势"。这正是这个说法在中文圈流传的原因：教程互相抄，没人去对官方文档。核查时只看中文结果会得出相反的结论，决定性的证据在 Oracle 自己的英文文档里。

**什么情况下结论会变：** Oracle 恢复旧额度并更新官方 FAQ。

完整检索证据：[`oracle-free-tier-arm-zh-evidence.md`](oracle-free-tier-arm-zh-evidence.md)
（2026-12-06 用 `scripts/check_claim.py` 检索）。
