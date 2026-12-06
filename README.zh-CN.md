# fact-check-skill

核查一个说法是否属实：对照网上的一手来源，逐条给结论，并附原文引用。给 AI 助手用的 skill（Claude Code、Grok，以及任何能读 `SKILL.md` 的 agent）。

[English](README.md)

## 能做什么

1. 把一个说法拆成可核查的事实。
2. 检索证据——agent 有搜索接口就用接口，没有就用自带脚本（`scripts/check_claim.py`，只用标准库，不用 key）。
3. 按来源层级逐条判断（先看一手来源），结论分五档：**属实 / 基本属实 / 误导 / 错误 / 无法核实**，每条都附引用和来源链接。

它不会在证据不支持的情况下下结论；搜不到就报**无法核实**，绝不会因为搜不到就说这个说法是错的。

## 安装

**Claude Code：**

```bash
cp -r fact-check-skill ~/.claude/skills/fact-check-skill
```

**其他 agent：** 把整个文件夹复制到你 agent 的 skills 目录。唯一要求是 agent 能读 `SKILL.md`、能跑 Python 3。

## 用法

让 agent 去核查：

```
fact-check "Epic's first holiday mystery game unlocks Dec 10, 2026"
```

或者直接跑检索脚本：

```bash
python3 scripts/check_claim.py --claim "Oracle free tier is 4 OCPU 24GB" --num 5
```

脚本会输出一份 markdown 证据包（来源 + 原文引用），agent 再根据它下结论。

## 示例

说法："Oracle Cloud Always Free includes 4 OCPU and 24 GB of RAM."

结论：**错误。** Oracle 在 2026 年 6 月把 ARM 免费额度砍半了，现在是 2 OCPU / 12 GB。完整证据和引用见 [`examples/oracle-free-tier-arm.md`](examples/oracle-free-tier-arm.md)。

中文核查示例见 [`examples/oracle-free-tier-arm-zh.md`](examples/oracle-free-tier-arm-zh.md)。

## 文件

- `SKILL.md` —— skill 定义：工作流、来源层级、规则。
- `scripts/check_claim.py` —— 检索脚本（只用标准库，不用 API key）。
- `references/verdicts.md` —— 结论标准和典型模式。
- `examples/` —— 真实跑出来的核查案例（英文 + 中文）。
- `README.md` —— 英文版。

## 协议

MIT，见 [LICENSE](LICENSE)。
