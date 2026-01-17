import os
from pathlib import Path

from data_loader import load_market_data
from profiler import time_and_memory, cprofile_run
from reporting import plot_runtime, plot_memory, write_complexity_report
from strategies import NaiveMovingAverageStrategy, WindowedMovingAverageStrategy, OptimizedFromNaiveStrategy


def take_first_n(ticks, n: int):
    return ticks[:n] if len(ticks) >= n else ticks


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    reports_dir = base_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    print("WORKING DIR:", os.getcwd())
    print("BASE DIR:", base_dir)
    print("REPORTS DIR:", reports_dir)

    ticks = load_market_data(str(base_dir / "market_data.csv"))

    sizes = [1000, 10000, 100000]
    window = 50

    results_by_strategy = {
        "NaiveMovingAverageStrategy": [],
        "WindowedMovingAverageStrategy": [],
        "OptimizedFromNaiveStrategy": [],
    }

    for n in sizes:
        sample = take_first_n(ticks, n)

        strategies = [
            ("NaiveMovingAverageStrategy", NaiveMovingAverageStrategy(window)),
            ("WindowedMovingAverageStrategy", WindowedMovingAverageStrategy(window)),
            ("OptimizedFromNaiveStrategy", OptimizedFromNaiveStrategy(window)),
        ]

        for name, strat in strategies:
            results_by_strategy[name].append(time_and_memory(strat, sample))

    cprofile_snippets = {}
    cprofile_sample = take_first_n(ticks, 10000)

    cprofile_snippets["NaiveMovingAverageStrategy"] = cprofile_run(
        NaiveMovingAverageStrategy(window), cprofile_sample, top_n=20
    )
    cprofile_snippets["WindowedMovingAverageStrategy"] = cprofile_run(
        WindowedMovingAverageStrategy(window), cprofile_sample, top_n=20
    )
    cprofile_snippets["OptimizedFromNaiveStrategy"] = cprofile_run(
        OptimizedFromNaiveStrategy(window), cprofile_sample, top_n=20
    )

    plot_runtime(results_by_strategy, out_dir=str(reports_dir))
    plot_memory(results_by_strategy, out_dir=str(reports_dir))

    report_path = base_dir / "complexity_report.md"
    write_complexity_report(
        results_by_strategy,
        out_path=str(report_path),
        cprofile_snippets=cprofile_snippets,
    )

    print("FILES IN REPORTS:", [p.name for p in reports_dir.glob("*")])
    print("REPORT FILE:", report_path)
    print("Done.")


if __name__ == "__main__":
    main()
