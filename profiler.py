
#Runtime and memory measurement
from __future__ import annotations

import cProfile
import io
import pstats
import time
import tracemalloc
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple

from models import MarketDataPoint, Strategy


@dataclass
class ProfileResult:
    n_ticks: int
    seconds: float
    peak_kb: int


def run_strategy(strategy: Strategy, ticks: List[MarketDataPoint]) -> int:
    signals_count = 0
    for t in ticks:
        signals = strategy.generate_signals(t)
        signals_count += len(signals)
    return signals_count


def time_and_memory(strategy: Strategy, ticks: List[MarketDataPoint]) -> ProfileResult:
    tracemalloc.start()
    t0 = time.perf_counter()

    _ = run_strategy(strategy, ticks)

    t1 = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return ProfileResult(
        n_ticks=len(ticks),
        seconds=(t1 - t0),
        peak_kb=int(peak / 1024),
    )


def cprofile_run(strategy: Strategy, ticks: List[MarketDataPoint], top_n: int = 20) -> str:
    pr = cProfile.Profile()
    pr.enable()
    _ = run_strategy(strategy, ticks)
    pr.disable()

    s = io.StringIO()
    stats = pstats.Stats(pr, stream=s).sort_stats("tottime")
    stats.print_stats(top_n)
    return s.getvalue()
