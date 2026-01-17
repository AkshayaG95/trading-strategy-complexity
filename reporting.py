#Markdown and plot generation
from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import matplotlib.pyplot as plt

from profiler import ProfileResult


def plot_runtime(results_by_strategy: Dict[str, List[ProfileResult]], out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    plt.figure()
    for name, rows in results_by_strategy.items():
        xs = [r.n_ticks for r in rows]
        ys = [r.seconds for r in rows]
        plt.plot(xs, ys, marker="o", label=name)
    plt.xlabel("Input size (ticks)")
    plt.ylabel("Runtime (seconds)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out / "runtime_vs_input.png")
    plt.close()


def plot_memory(results_by_strategy: Dict[str, List[ProfileResult]], out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    plt.figure()
    for name, rows in results_by_strategy.items():
        xs = [r.n_ticks for r in rows]
        ys = [r.peak_kb for r in rows]
        plt.plot(xs, ys, marker="o", label=name)
    plt.xlabel("Input size (ticks)")
    plt.ylabel("Peak memory (KB)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out / "memory_vs_input.png")
    plt.close()


def write_complexity_report(
    results_by_strategy: Dict[str, List[ProfileResult]],
    out_path: str,
    cprofile_snippets: Dict[str, str],
) -> None:
    p = Path(out_path)

    lines: List[str] = []
    lines.append("# Complexity Report\n")

    lines.append("## Benchmark Results\n")
    lines.append("| Strategy | Ticks | Runtime (s) | Peak Memory (KB) |")
    lines.append("|---|---:|---:|---:|")
    for strat, rows in results_by_strategy.items():
        for r in rows:
            lines.append(f"| {strat} | {r.n_ticks} | {r.seconds:.6f} | {r.peak_kb} |")
    lines.append("")

    lines.append("## Plots\n")
    lines.append("- `reports/runtime_vs_input.png`")
    lines.append("- `reports/memory_vs_input.png`\n")

    lines.append("## cProfile Hotspots (Top)\n")
    for strat, text in cprofile_snippets.items():
        lines.append(f"### {strat}\n")
        lines.append("```")
        lines.append(text.strip())
        lines.append("```\n")

    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines), encoding="utf-8")
