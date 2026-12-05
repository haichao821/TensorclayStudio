#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TensorclayStudio 发行产物一次性整理脚本（2026-12-04）。

整理规则
  1. 可执行文件统一进 bin/<版本>/，按「产品-版本-平台-架构」命名。平台与架构取 file(1)
     的实测结果：各目录内后缀为 .exe 的产物是 PE32+ x86-64，无后缀的产物是
     Mach-O arm64；V07S01 的 Windows 产物原名带 -mac-，此处按实测结果改正。
  2. 每版其余产物进 releases/<版本>/，中文目录与文件名原样保留，项目文件内的引用不再
     因为二次改名而牵动。
  3. 跨版本逐字节相同的说明性材料只留一份，集中到 docs/。
  4. 原始 zip 分发包进 archive/，去掉「版本更新」等中文后缀。
  5. 清掉 .DS_Store、空目录 tensorumats，以及 M07 beta 目录副本（全部文件已与 stable
     目录逐字节比对；其 zip 仍留在 archive/）。

安全约定：先规划、再预检、最后执行。预检若发现目标已存在或源缺失，整批中止，不落改动。
所有删除动作先做 sha256 比对，比对不一致即中止。.git 与 .zmsh_ai 不在处理范围内。
目录的空目录判定在执行时现判（搬空之后），不在预检时判。

用法：
  python3 tools/reorganize_releases.py            # 只打印计划
  python3 tools/reorganize_releases.py --apply    # 落盘
"""

import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPLY = "--apply" in sys.argv

VERSIONS = [
    ("R2026V05", "Tensorclay-R2026V05版本更新", [
        ("Tensorclay-cli-mac", "Tensorclay-R2026V05-macos-arm64"),
        ("Tensorclay-cli.exe", "Tensorclay-R2026V05-windows-x86_64.exe"),
    ]),
    ("R2026V05S02", "Tensorclay-R2026V05S02版本更新", [
        ("Tensorclay-mac-R2026V05S02", "Tensorclay-R2026V05S02-macos-arm64"),
        ("Tensorclay-R2026V05S02.exe", "Tensorclay-R2026V05S02-windows-x86_64.exe"),
    ]),
    ("R2026V07S01", "Tensorclay-R2026V07S01版本更新", [
        ("Tensorclay-mac-R2026V07S01", "Tensorclay-R2026V07S01-macos-arm64"),
        ("Tensorclay-mac-R2026V07S01.exe", "Tensorclay-R2026V07S01-windows-x86_64.exe"),
    ]),
    ("R2026M07", "Tensorclay-R2026M07_stable版本更新0718", [
        ("Tensorclay-cli-mac-R2026M07_stable", "Tensorclay-R2026M07-macos-arm64"),
        ("Tensorclay-cli-R2026M07_stable.exe", "Tensorclay-R2026M07-windows-x86_64.exe"),
    ]),
]

# 在各版目录内先改名，随后随整目录搬入 releases/（键为版本目录内的相对路径）
RENAMES = {
    "R2026M07": [
        ("Tensorclay2026-三轴试验数据测试文档-基础功能/Tensorclay-R2026M07_beta-版本测试文件.json",
         "Tensorclay-R2026M07-版本测试文件.json"),
    ],
}

BETA_DIR = "Tensorclay-R2026M07_beta版本更新0714"
STABLE_DIR = "Tensorclay-R2026M07_stable版本更新0718"

# 说明性材料：跨版本重复且逐字节相同，保留单份，源取最新可见副本
DOCS = [
    (STABLE_DIR + "/TensorClay岩土本构模型单元计算工具系统配置.pdf",
     "docs/TensorClay-系统配置说明.pdf"),
    ("Tensorclay-R2026V07S01版本更新/TensorClay本构模型参数配置界面.png",
     "docs/TensorClay-本构模型参数配置界面.png"),
    ("Tensorclay-R2026V07S01版本更新/TensorClay专业绘图模式配置界面.png",
     "docs/TensorClay-专业绘图模式配置界面.png"),
]

# 与上面三份重复、需要删除的副本（删除前比对 sha256）。beta 目录内的那份 pdf 不列入：
# 整个 beta 目录在删除前已与 stable 目录逐文件比对通过，随目录一并移除。
DOC_DUPES = [
    "Tensorclay-R2026V05S02版本更新/TensorClay本构模型参数配置界面.png",
    "Tensorclay-R2026V05S02版本更新/TensorClay专业绘图模式配置界面.png",
]

ZIPS = [
    ("Tensorclay-R2026V05版本更新.zip", "Tensorclay-R2026V05.zip"),
    ("Tensorclay-R2026V05S02版本更新.zip", "Tensorclay-R2026V05S02.zip"),
    ("Tensorclay-R2026V07S01版本更新.zip", "Tensorclay-R2026V07S01.zip"),
    (BETA_DIR + ".zip", "Tensorclay-R2026M07_beta-0714.zip"),
    (STABLE_DIR + ".zip", "Tensorclay-R2026M07_stable-0718.zip"),
]

# 根目录与版本目录内重复的说明文件
ROOT_MD = "Tensorclay-R2026V05版本更新说明.md"
ROOT_MD_TWIN = "Tensorclay-R2026V05版本更新/版本更新说明.md"


# ---------- 基础工具 ----------

def rel(p):
    return p.relative_to(ROOT).as_posix()


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tree_files(d):
    """目录下全部文件的 {相对路径: 绝对路径}，跳过 .DS_Store（各机不可比）。"""
    return {p.relative_to(d).as_posix(): p
            for p in sorted(d.rglob("*")) if p.is_file() and p.name != ".DS_Store"}


def ds_store_files():
    out = []
    for p in ROOT.rglob(".DS_Store"):
        parts = set(p.relative_to(ROOT).parts)
        if ".git" in parts or ".zmsh_ai" in parts:
            continue
        out.append(p)
    return sorted(out)


# ---------- 规划 ----------

def build_plan(problems):
    plan = []

    # 1. .DS_Store
    for p in ds_store_files():
        plan.append(("delete", p, None))

    # 2. 空目录 tensorumats
    empt = ROOT / STABLE_DIR / "tensorumats"
    if empt.is_dir():
        if list(empt.iterdir()):
            problems.append("目录非空，未按空目录处理: " + rel(empt))
        else:
            plan.append(("rmdir", empt, None))

    # 3. M07 beta 目录副本：逐文件比对后删除
    beta, stab = ROOT / BETA_DIR, ROOT / STABLE_DIR
    if beta.is_dir():
        bf, sf = tree_files(beta), tree_files(stab)
        only_b = sorted(set(bf) - set(sf))
        if only_b:
            problems.append("beta 目录有 stable 目录没有的文件，不能按副本删除: "
                            + ", ".join(only_b[:5]))
        else:
            diff = [k for k, p in bf.items() if sha256(p) != sha256(sf[k])]
            if diff:
                problems.append("beta 与 stable 存在内容不同的文件，不能按副本删除: "
                                + ", ".join(diff[:5]))
            else:
                print("比对通过：%s 的 %d 个文件与 %s 逐字节相同（.DS_Store 除外）"
                      % (BETA_DIR, len(bf), STABLE_DIR))
                plan.append(("delete", beta, None))

    # 4. 说明性材料去重（源文件名到保留件的索引）
    kept = {Path(s).name: ROOT / s for s, _ in DOCS}
    for src, dst in DOCS:
        plan.append(("move", ROOT / src, ROOT / dst))
    for d in DOC_DUPES:
        p = ROOT / d
        twin = kept.get(p.name)
        if twin is None:
            problems.append("找不到可对照的保留副本: " + d)
        elif not p.exists():
            problems.append("副本缺失: " + d)
        elif sha256(p) != sha256(twin):
            problems.append("副本与保留件内容不同，不删: " + d)
        else:
            plan.append(("delete", p, None))

    # 5. 各版目录：先目录内改名，再可执行文件进 bin，其余进 releases
    for tok, srcdir, bins in VERSIONS:
        src = ROOT / srcdir
        if not src.is_dir():
            problems.append("版本目录缺失: " + srcdir)
            continue
        for oldrel, newname in RENAMES.get(tok, []):
            s = src / oldrel
            plan.append(("move", s, s.with_name(newname)))
        plan.append(("mkdir", None, ROOT / "bin" / tok))
        plan.append(("mkdir", None, ROOT / "releases" / tok))
        taken = set()
        for old, new in bins:
            plan.append(("move", src / old, ROOT / "bin" / tok / new))
            taken.add(old)
        for d in DOC_DUPES + [s for s, _ in DOCS]:
            if d.startswith(srcdir + "/"):
                taken.add(d[len(srcdir) + 1:])
        for entry in sorted(src.iterdir()):
            if entry.name in taken or entry.name == ".DS_Store" or entry.name == "tensorumats":
                continue
            plan.append(("move", entry, ROOT / "releases" / tok / entry.name))
        plan.append(("rmdir", src, None))

    # 6. zip 归档
    plan.append(("mkdir", None, ROOT / "archive"))
    for old, new in ZIPS:
        plan.append(("move", ROOT / old, ROOT / "archive" / new))

    # 7. 根目录重复说明
    twin = ROOT / ROOT_MD_TWIN
    p = ROOT / ROOT_MD
    if p.exists() and twin.exists():
        if sha256(p) != sha256(twin):
            problems.append("根目录说明与版本目录内的说明内容不同，不删: " + ROOT_MD)
        else:
            plan.append(("delete", p, None))

    return plan


def preflight(plan, problems):
    seen = set()
    for kind, src, dst in plan:
        if kind in ("move", "delete", "rmdir"):
            if src is None or not src.exists():
                problems.append("源缺失: " + (rel(src) if src else "?"))
                continue
        if kind == "move":
            if dst.exists() and rel(dst) not in seen:
                problems.append("目标已存在: " + rel(dst))
            if rel(dst) in seen:
                problems.append("目标重复: " + rel(dst))
            seen.add(rel(dst))
    return problems


# ---------- 打印与执行 ----------

def render(plan):
    for i, (kind, src, dst) in enumerate(plan, 1):
        if kind == "mkdir":
            print("[%03d] mkdir   %s" % (i, rel(dst)))
        elif kind == "move":
            print("[%03d] move    %s\n              -> %s" % (i, rel(src), rel(dst)))
        elif kind == "delete":
            print("[%03d] delete  %s" % (i, rel(src)))
        elif kind == "rmdir":
            print("[%03d] rmdir   %s" % (i, rel(src)))


def execute(plan):
    for i, (kind, src, dst) in enumerate(plan, 1):
        if kind == "mkdir":
            dst.mkdir(parents=True, exist_ok=True)
        elif kind == "move":
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            print("[%03d] moved   %s -> %s" % (i, rel(src), rel(dst)))
        elif kind == "delete":
            if src.is_dir():
                shutil.rmtree(src)
            else:
                src.unlink()
            print("[%03d] deleted %s" % (i, rel(src)))
        elif kind == "rmdir":
            left = [p.name for p in src.iterdir()]
            if left:
                raise RuntimeError("待删目录非空: %s 剩余 %s" % (rel(src), left))
            src.rmdir()
            print("[%03d] rmdir   %s" % (i, rel(src)))


def print_hashes():
    targets = []
    for tok, _, bins in VERSIONS:
        for _, new in bins:
            targets.append(ROOT / "bin" / tok / new)
    for _, new in ZIPS:
        targets.append(ROOT / "archive" / new)
    print("\n=== SHA256 ===")
    for p in targets:
        if p.exists():
            print(sha256(p) + "  " + rel(p))
        else:
            print("缺失  " + rel(p))


def print_tree():
    print("\n=== 结果 ===")
    for top in ("bin", "releases", "docs", "archive"):
        base = ROOT / top
        if not base.is_dir():
            print(top + "/  (无)")
            continue
        for d in sorted(base.iterdir()):
            if d.is_dir():
                print("%s/%s/  (%d 项)" % (top, d.name, len(list(d.iterdir()))))
            else:
                print("%s/%s" % (top, d.name))


def main():
    problems = []
    plan = build_plan(problems)
    preflight(plan, problems)
    if problems:
        print("预检未通过，未落任何改动：")
        for p in problems:
            print("  - " + p)
        return 1
    print("预检通过，共 %d 个动作。" % len(plan))
    if not APPLY:
        print("（dry-run，未落盘；加 --apply 执行）\n")
        render(plan)
        return 0
    print("执行：\n")
    execute(plan)
    print_hashes()
    print_tree()
    return 0


if __name__ == "__main__":
    sys.exit(main())
