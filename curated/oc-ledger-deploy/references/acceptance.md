# 验收

部署完成的标准是“零人工讲解”三条，逐条核对，全绿才算完成：

1. 新 agent 不需要人工讲解，能答出：方案位置、最近记录、写入路径。
2. 一次试写入落在正确目录：在 `100_Works/` 下建一个试项目目录并写入试文件，核对落点无误后删除该试目录；流水写入不做试写，以部署收尾产生的真实首条流水为验证凭据，不写试流水、不删除任何流水（流水永留，见 templates.md 的 memory-system 模板保留节）。
3. 自检全绿：目录结构与 templates.md 一致；根 `README.md` 路径映射正确；记忆落点正确（`MEMORY.md` 格式四字段、流水按实例分文件、HANDOFF 协调者唯一写入且现役索引含本实例、自己的 ACTIVE 文件在位且线程 ≤3 条）；项目清单核验通过（各项目 `MANIFEST.sha256` 以 sha256sum -c 核验，覆盖该项目交付物本体，范围内为空时可缺席）；项目正文与草稿箱内容已忽略（`git status` 不出现 `100_Works/` 下的非 `.md` 正文文件与 `.agents/drafts/` 下的草稿内容，`.agents/drafts/.gitkeep` 占位除外）；`MEMORY.md` 无重复结论；脚本在位：`extract.py --dry-run` 退出 0、`check_notes.py`/`check_handoff.py`/`check_active.py`/`build_indexes.py` 在位且可运行、`.githooks/pre-commit` 在位且 `git config core.hooksPath` 为 `.githooks`（ADR-0050）；知识库骨架在位（`050_Knowledge/AGENTS.md` 契约、`INDEX.md` 占位、旧库 `Obsidian/` 只建空目录且被忽略）；八份首批规则模块在位；空目录骨架完整：`git ls-files` 含全部应占位空目录的 `.gitkeep`（清单见 templates.md「建目录」一节）。

自检命令示例：

```bash
cd "$ROOT"
find . -maxdepth 2 -not -path "./400_Code/*" -not -path "./.git" -not -path "./.git/*" | sort
git status --short
git check-ignore -v --no-index 400_Code .artifacts 000_Inbox .agents/skills .agents/drafts
git ls-files | grep -c '\.gitkeep$'
git config core.hooksPath
python3 .agents/scripts/check_handoff.py && python3 .agents/scripts/check_active.py
```

自检不验证 skill，连版本号也不查；skill 收口归事实源仓库。自检只查结构、路径映射、记忆落点、资产哈希、忽略口径、`MEMORY.md` 格式和抽取脚本。

验收通过后做一次收尾：写当日流水，更新自己的 ACTIVE 文件，`HANDOFF.md` 由协调者登记现役实例索引，提交根仓库。

```bash
cd "$ROOT"
git add -A
git commit -m "chore: workspace deployed and verified"
```

收尾提交只在工作区有改动时执行。重跑验收时工作区干净、无新提交，即证明幂等成立。
