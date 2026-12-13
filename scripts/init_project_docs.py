#!/usr/bin/env python3
"""建立手游项目的岗位产出目录与交接台账。

用法:
    python init_project_docs.py <项目目录> [--name 项目名]

只创建缺失的目录与空台账，已存在的文件一律不动。
"""

import argparse
import csv
import sys
from pathlib import Path

SECTIONS = [
    "00_立项",
    "10_策划/系统策划案",
    "10_策划/数值",
    "10_策划/需求单",
    "20_程序/技术方案",
    "20_程序/协议",
    "30_美术/风格规范",
    "30_美术/界面",
    "30_美术/原画",
    "30_美术/动画特效",
    "40_音频",
    "50_测试运营/测试用例",
    "50_测试运营/BUG台账",
    "90_版本",
]

LEDGER_HEADER = [
    "编号",
    "来源岗位",
    "目标岗位",
    "一句话需求",
    "必要输入",
    "期望输出",
    "验收标准",
    "截止",
    "阻塞项",
    "状态",
]


def build(root: Path, name: str) -> None:
    created_dirs, created_files = [], []

    for section in SECTIONS:
        target = root / section
        if not target.exists():
            target.mkdir(parents=True)
            created_dirs.append(section)

    readme = root / "README.md"
    if not readme.exists():
        readme.write_text(
            f"# {name}\n\n"
            "按岗位分工产出。一个文件只有一个主人，改动前先看交接台账。\n\n"
            "| 目录 | 归属岗位 |\n|---|---|\n"
            "| 00_立项 | PROD |\n"
            "| 10_策划/系统策划案、需求单 | SYS |\n"
            "| 10_策划/数值 | NUM |\n"
            "| 20_程序/技术方案 | LEAD |\n"
            "| 20_程序/协议 | SRV |\n"
            "| 30_美术/风格规范 | AD |\n"
            "| 30_美术/界面 | UI |\n"
            "| 30_美术/原画 | ART |\n"
            "| 30_美术/动画特效 | FX |\n"
            "| 40_音频 | AUD |\n"
            "| 50_测试运营 | QA |\n"
            "| 90_版本 | PROD / QA |\n",
            encoding="utf-8",
        )
        created_files.append("README.md")

    ledger = root / "交接台账.csv"
    if not ledger.exists():
        with ledger.open("w", newline="", encoding="utf-8-sig") as fh:
            csv.writer(fh).writerow(LEDGER_HEADER)
        created_files.append("交接台账.csv")

    print(f"项目目录: {root}")
    print(f"新建目录 {len(created_dirs)} 个，新建文件 {len(created_files)} 个")
    for item in created_dirs:
        print(f"  + {item}/")
    for item in created_files:
        print(f"  + {item}")
    if not created_dirs and not created_files:
        print("目录已存在，未做任何改动。")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    parser = argparse.ArgumentParser(description="初始化手游工作室项目产出目录")
    parser.add_argument("project_dir", help="项目根目录，不存在会自动创建")
    parser.add_argument("--name", default=None, help="项目名，默认取目录名")
    args = parser.parse_args()

    root = Path(args.project_dir).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    build(root, args.name or root.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
