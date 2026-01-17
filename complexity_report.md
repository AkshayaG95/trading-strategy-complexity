# Complexity Report

## Benchmark Results

| Strategy | Ticks | Runtime (s) | Peak Memory (KB) |
|---|---:|---:|---:|
| NaiveMovingAverageStrategy | 1000 | 0.002636 | 9 |
| NaiveMovingAverageStrategy | 10000 | 0.143212 | 83 |
| NaiveMovingAverageStrategy | 100000 | 13.368123 | 782 |
| WindowedMovingAverageStrategy | 1000 | 0.001106 | 1 |
| WindowedMovingAverageStrategy | 10000 | 0.011102 | 0 |
| WindowedMovingAverageStrategy | 100000 | 0.113017 | 0 |
| OptimizedFromNaiveStrategy | 1000 | 0.001222 | 1 |
| OptimizedFromNaiveStrategy | 10000 | 0.012226 | 0 |
| OptimizedFromNaiveStrategy | 100000 | 0.125983 | 0 |

## Plots

- `reports/runtime_vs_input.png`
- `reports/memory_vs_input.png`

## cProfile Hotspots (Top)

### NaiveMovingAverageStrategy

```
50002 function calls in 0.142 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    10000    0.133    0.000    0.133    0.000 {built-in method builtins.sum}
    10000    0.005    0.000    0.139    0.000 /Users/akshayaganesh/PycharmProjects/PythonProject/strategies.py:12(generate_signals)
        1    0.002    0.002    0.142    0.142 /Users/akshayaganesh/PycharmProjects/PythonProject/profiler.py:23(run_strategy)
    20000    0.001    0.000    0.001    0.000 {built-in method builtins.len}
    10000    0.000    0.000    0.000    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### WindowedMovingAverageStrategy

```
59952 function calls in 0.011 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    10000    0.008    0.000    0.009    0.000 /Users/akshayaganesh/PycharmProjects/PythonProject/strategies.py:30(generate_signals)
        1    0.002    0.002    0.011    0.011 /Users/akshayaganesh/PycharmProjects/PythonProject/profiler.py:23(run_strategy)
    30000    0.001    0.000    0.001    0.000 {built-in method builtins.len}
     9950    0.000    0.000    0.000    0.000 {method 'popleft' of 'collections.deque' objects}
    10000    0.000    0.000    0.000    0.000 {method 'append' of 'collections.deque' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

### OptimizedFromNaiveStrategy

```
69952 function calls in 0.012 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    10000    0.008    0.000    0.009    0.000 /Users/akshayaganesh/PycharmProjects/PythonProject/strategies.py:30(generate_signals)
        1    0.002    0.002    0.012    0.012 /Users/akshayaganesh/PycharmProjects/PythonProject/profiler.py:23(run_strategy)
    10000    0.001    0.000    0.010    0.000 /Users/akshayaganesh/PycharmProjects/PythonProject/strategies.py:51(generate_signals)
    30000    0.001    0.000    0.001    0.000 {built-in method builtins.len}
    10000    0.000    0.000    0.000    0.000 {method 'append' of 'collections.deque' objects}
     9950    0.000    0.000    0.000    0.000 {method 'popleft' of 'collections.deque' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```
