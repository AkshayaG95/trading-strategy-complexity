# TRADING STRATEGY RUNTIME AND SPACE COMPLEXITY ANALYSIS

This project analyzes how algorithmic design choices affect runtime and memory usage
in financial trading systems. Multiple moving-average-based trading strategies are
implemented, profiled, and compared using both theoretical Big-O analysis and empirical
benchmarking.

---

## PROJECT STRUCTURE

PythonProject/
├── data_loader.py # CSV ingestion logic
├── models.py # MarketDataPoint and Strategy base class  
├── strategies.py # Trading strategy implementations  
├── profiler.py # Runtime and memory profiling utilities  
├── reporting.py # Plot and markdown report generation  
├── main.py # Orchestrates ingestion, execution, profiling  
├── market_data.csv # Input market data  
├── reports/ # Generated plots  
│ ├── runtime_vs_input.png  
│ └── memory_vs_input.png  
├── complexity_report.md  
└── tests/ # Unit tests  

---

## SETUP INSTRUCTIONS

### 1. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate
```
This command sequence creates a Python virtual environment and activates it.
Using a virtual environment ensures that project dependencies are isolated
from the system-wide Python installation.

### 2. Install dependencies

pip install matplotlib pytest
This project is compatible with Python 3.9 using matplotlib 3.9.4.

### 3. Running the project

python main.py
This performs:
1. CSV ingestion into immutable data objects
2. Strategy execution for the market data
3. Runtime and memory profiling
4. Performance visualization
5. Markdown report generation

---

## OUTPUT ARTIFACTS

After execution, the following files are generated:
1. reports/runtime_vs_input.png
2. reports/memory_vs_input.png
3. complexity_report.md

---

## TRADING STRATEGIES

### NaiveMovingAverageStrategy
1. Recomputes the moving average from scratch at each tick
2. Time Complexity: O(n) per tick
3. Space Complexity: O(n)

### WindowedMovingAverageStrategy
1. Maintains a fixed-size rolling window
2. Time Complexity: O(1) per tick
3. Space Complexity: O(k), where k is the window size

### OptimizedFromNaiveStrategy
1. Refactored implementation using incremental updates
2. Matches the optimized complexity of the windowed strategy

---

## TESTING

Run unit tests using:
pytest

Tests validate:
1. Strategy correctness
2. Signal consistency between naive and optimized implementations
3. Edge-case handling

---

## PROFILING TOOLS USED

1. time.perf_counter for execution time measurement
2. tracemalloc for peak memory usage
3. cProfile for identifying performance hotspots

--------------------------------------------------------------------------------------------------