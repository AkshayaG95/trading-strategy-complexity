from __future__ import annotations

import time
import tracemalloc
from datetime import datetime, timedelta, timezone
from typing import List

from models import MarketDataPoint
from profiler import cprofile_run, run_strategy
from strategies import (
    NaiveMovingAverageStrategy,
    WindowedMovingAverageStrategy,
    OptimizedFromNaiveStrategy,
)


def make_ticks(prices: List[float]) -> List[MarketDataPoint]:
    base_time = datetime(2026, 1, 1, tzinfo=timezone.utc)
    return [
        MarketDataPoint(
            timestamp=base_time + timedelta(minutes=i),
            symbol="SPY",
            price=float(price),
        )
        for i, price in enumerate(prices)
    ]


def make_ticks_n(n: int, start_price: float = 100.0) -> List[MarketDataPoint]:
    base_time = datetime(2026, 1, 1, tzinfo=timezone.utc)
    price = float(start_price)

    ticks: List[MarketDataPoint] = []
    for i in range(n):
        price *= 1.0001 if (i % 2 == 0) else 0.9999
        ticks.append(
            MarketDataPoint(
                timestamp=base_time + timedelta(minutes=i),
                symbol="SPY",
                price=price,
            )
        )
    return ticks


def time_and_peak_kb(strategy, ticks: List[MarketDataPoint]) -> tuple[float, float]:
    tracemalloc.start()
    t0 = time.perf_counter()
    run_strategy(strategy, ticks)
    seconds = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    peak_kb = peak / 1024.0
    return seconds, peak_kb


def test_windowed_and_optimized_produce_same_signals():
    prices = [10, 11, 12, 13, 12, 11, 10, 9, 10, 11]
    ticks = make_ticks(prices)

    windowed = WindowedMovingAverageStrategy(window=3)
    optimized = OptimizedFromNaiveStrategy(window=3)

    windowed_signals = [windowed.generate_signals(t)[0] for t in ticks]
    optimized_signals = [optimized.generate_signals(t)[0] for t in ticks]

    assert windowed_signals == optimized_signals


def test_optimized_matches_windowed():
    prices = [100, 101, 102, 103, 102, 101, 100]
    ticks = make_ticks(prices)

    windowed = WindowedMovingAverageStrategy(window=4)
    optimized = OptimizedFromNaiveStrategy(window=4)

    w_signals = [windowed.generate_signals(t)[0] for t in ticks]
    o_signals = [optimized.generate_signals(t)[0] for t in ticks]

    assert w_signals == o_signals


def test_single_tick_returns_signal():
    tick = MarketDataPoint(
        timestamp=datetime.now(timezone.utc),
        symbol="SPY",
        price=100.0,
    )

    strat = NaiveMovingAverageStrategy(window=5)
    signals = strat.generate_signals(tick)

    assert isinstance(signals, list)
    assert len(signals) == 1
    assert signals[0] in {"BUY", "SELL", "HOLD"}


def test_naive_returns_valid_signals_for_all_ticks():
    prices = [10, 11, 12, 13, 12, 11, 10, 9, 10, 11]
    ticks = make_ticks(prices)

    strat = NaiveMovingAverageStrategy(window=3)
    signals = [strat.generate_signals(t)[0] for t in ticks]

    assert all(s in {"BUY", "SELL", "HOLD"} for s in signals)
    assert len(signals) == len(ticks)


def test_optimized_under_1s_and_under_100mb_for_100k():
    ticks = make_ticks_n(100_000)

    strat = OptimizedFromNaiveStrategy(window=50)
    seconds, peak_kb = time_and_peak_kb(strat, ticks)

    assert seconds < 1.0, f"Optimized took {seconds:.3f}s (expected < 1.0s)"
    assert peak_kb < 100_000, f"Peak memory {peak_kb:.0f} KB (expected < 100,000 KB)"


def test_profiling_output_includes_expected_hotspots():
    ticks = make_ticks_n(10_000)

    naive_out = cprofile_run(NaiveMovingAverageStrategy(window=50), ticks, top_n=25)
    assert "generate_signals" in naive_out
    assert ("builtins.sum" in naive_out) or ("sum" in naive_out)

    win_out = cprofile_run(WindowedMovingAverageStrategy(window=50), ticks, top_n=25)
    assert "generate_signals" in win_out
    assert ("deque" in win_out) or ("popleft" in win_out) or ("append" in win_out)

    opt_out = cprofile_run(OptimizedFromNaiveStrategy(window=50), ticks, top_n=25)
    assert "generate_signals" in opt_out
    assert ("deque" in opt_out) or ("popleft" in opt_out) or ("append" in opt_out)
