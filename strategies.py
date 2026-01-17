#Naive and optimized strategy implementations
from collections import deque
from typing import Deque, List
from models import MarketDataPoint, Strategy


class NaiveMovingAverageStrategy(Strategy):
    def __init__(self, window: int) -> None:
        self.window = window
        self.prices: List[float] = []

    def generate_signals(self, tick: MarketDataPoint) -> List[str]:
        self.prices.append(tick.price)

        avg = sum(self.prices) / len(self.prices)

        if tick.price > avg:
            return ["BUY"]
        if tick.price < avg:
            return ["SELL"]
        return ["HOLD"]


class WindowedMovingAverageStrategy(Strategy):
    def __init__(self, window: int) -> None:
        self.window = window
        self.buf: Deque[float] = deque()
        self.running_sum: float = 0.0

    def generate_signals(self, tick: MarketDataPoint) -> List[str]:
        self.buf.append(tick.price)
        self.running_sum += tick.price

        if len(self.buf) > self.window:
            removed = self.buf.popleft()
            self.running_sum -= removed

        avg = self.running_sum / len(self.buf)

        if tick.price > avg:
            return ["BUY"]
        if tick.price < avg:
            return ["SELL"]
        return ["HOLD"]


class OptimizedFromNaiveStrategy(Strategy):
    def __init__(self, window: int) -> None:
        self._impl = WindowedMovingAverageStrategy(window)

    def generate_signals(self, tick: MarketDataPoint) -> List[str]:
        return self._impl.generate_signals(tick)
