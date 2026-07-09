#!/usr/bin/env python3
"""
Meeting Cost Ticker 💸
======================

一场会议正在实时烧多少钱？这个小工具会在终端里跑一个"会议收费表"，
根据参会人数和平均时薪，实时显示这场会议已经花掉了多少钱。

灵感来源：程序员开会时脑子里总有个声音在算"这场会到底值多少钱"，
干脆把这个声音具象化成一个跑表。

用法:
    python meeting_cost.py --people 6 --hourly-rate 150
    python meeting_cost.py --people 8 --hourly-rate 200 --currency "¥"
    python meeting_cost.py --people 5 --hourly-rate 100 --duration 15   # 非交互模式，直接算 15 分钟的账
"""

from __future__ import annotations

import argparse
import sys
import time

for _stream_name in ("stdout", "stderr"):
    _stream = getattr(sys, _stream_name)
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def compute_cost(people: int, hourly_rate: float, elapsed_seconds: float) -> float:
    """核心计费公式：人数 * 时薪 * (已过秒数 / 3600)。"""
    if people < 0 or hourly_rate < 0 or elapsed_seconds < 0:
        raise ValueError("people、hourly_rate、elapsed_seconds 必须为非负数")
    return people * hourly_rate * (elapsed_seconds / 3600.0)


def format_money(amount: float, currency: str) -> str:
    return f"{currency}{amount:,.2f}"


def verdict_for_cost(amount: float) -> str:
    """按花费金额给出一句吐槽。"""
    if amount < 50:
        return "还好，喝杯咖啡的钱。"
    if amount < 300:
        return "一顿像样的团建餐钱，希望议题配得上这个价。"
    if amount < 1000:
        return "够请全组吃一顿火锅了，这个决定最好是值得的。"
    if amount < 5000:
        return "已经烧掉了一台不错的笔记本电脑，麻烦讲重点。"
    return "堪比一次小型团建旅游的预算，建议直接发个文档异步同步。"


def run_live_ticker(people: int, hourly_rate: float, currency: str, tick_seconds: float = 1.0) -> None:
    print("=" * 52)
    print("  💸 Meeting Cost Ticker")
    print(f"  参会人数: {people}  |  人均时薪: {format_money(hourly_rate, currency)}")
    print("  按 Ctrl+C 结束会议并查看总结")
    print("=" * 52)

    start = time.time()
    try:
        while True:
            elapsed = time.time() - start
            cost = compute_cost(people, hourly_rate, elapsed)
            mins, secs = divmod(int(elapsed), 60)
            print(f"\r  ⏱ {mins:02d}:{secs:02d}   已花费: {format_money(cost, currency)}   ", end="", flush=True)
            time.sleep(tick_seconds)
    except KeyboardInterrupt:
        elapsed = time.time() - start
        cost = compute_cost(people, hourly_rate, elapsed)
        print()
        print("=" * 52)
        print(f"  会议结束，总时长 {int(elapsed // 60)} 分 {int(elapsed % 60)} 秒")
        print(f"  总花费: {format_money(cost, currency)}")
        print(f"  评语: {verdict_for_cost(cost)}")
        print("=" * 52)


def run_one_shot(people: int, hourly_rate: float, currency: str, duration_minutes: float) -> None:
    cost = compute_cost(people, hourly_rate, duration_minutes * 60)
    print("=" * 52)
    print("  💸 Meeting Cost Ticker (一次性估算模式)")
    print(f"  参会人数: {people}  |  人均时薪: {format_money(hourly_rate, currency)}  |  时长: {duration_minutes} 分钟")
    print(f"  预计花费: {format_money(cost, currency)}")
    print(f"  评语: {verdict_for_cost(cost)}")
    print("=" * 52)


def main() -> int:
    parser = argparse.ArgumentParser(description="实时估算一场会议正在烧多少钱。")
    parser.add_argument("--people", type=int, required=True, help="参会人数")
    parser.add_argument("--hourly-rate", type=float, required=True, help="人均时薪")
    parser.add_argument("--currency", type=str, default="¥", help="货币符号，默认 ¥")
    parser.add_argument("--duration", type=float, default=None, help="若指定分钟数，则直接一次性估算，不进入实时跑表模式")
    args = parser.parse_args()

    if args.duration is not None:
        run_one_shot(args.people, args.hourly_rate, args.currency, args.duration)
    else:
        run_live_ticker(args.people, args.hourly_rate, args.currency)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
