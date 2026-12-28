#!/usr/bin/env python3
"""校验用例草稿对注册表的引用：表外账号、未定义步骤块、unconfirmed 路径、手写展开。"""
import argparse, re, sys
from pathlib import Path

def load_accounts(ctx):
    text = (ctx / "accounts.md").read_text(encoding="utf-8")
    return set(re.findall(r"^\|\s*([^|]+?)\s*\|", text, re.M)) - {"角色", "---"}

def load_steps(ctx):
    text = (ctx / "steps.md").read_text(encoding="utf-8")
    blocks = {}
    for name, body in re.findall(r"^##\s+(@\w+)\s*$(.*?)(?=^##\s+@|\Z)", text, re.M | re.S):
        blocks[name] = body
    return blocks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("draft"); ap.add_argument("--context", required=True)
    args = ap.parse_args()
    ctx = Path(args.context); draft = Path(args.draft).read_text(encoding="utf-8")
    accounts, steps = load_accounts(ctx), load_steps(ctx)
    violations = []
    for role in re.findall(r'@\w+\(role="([^"]+)"\)', draft):
        if role not in accounts:
            violations.append(f"表外账号角色: {role}（应标 TBD 问主人，禁止编造）")
    for name in set(re.findall(r"@\w+", draft)):
        if name not in steps:
            violations.append(f"未定义步骤块: {name}")
        elif "unconfirmed" in steps[name]:
            violations.append(f"引用含 unconfirmed 路径的步骤块: {name}（不得进成品）")
    for name, body in steps.items():
        first = next((l.strip() for l in body.splitlines() if re.match(r"\s*1\.", l)), None)
        if first and first[2:].strip() in draft:
            violations.append(f"手写展开已有步骤块 {name}（应短式引用 {name}）")
    for v in violations: print("违规:", v)
    print(f"汇总：{len(violations)} 项违规")
    return int(bool(violations))

if __name__ == "__main__":
    sys.exit(main())
