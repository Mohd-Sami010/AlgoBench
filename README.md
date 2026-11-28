# AlgoBench: Automated Algorithm Benchmarking & Reporting Tool

A Python tool that benchmarks compiled C++ programs against each other across multiple input sizes, then automatically produces a results table, a performance plot, and a full Markdown report (including the source code of each algorithm).

Built to compare **Counting Sort (O(n + k))** against **Merge Sort (O(n log n))**, but works with any C++ executable that accepts an input size as a command-line argument.

![Performance plot](Results/plot.png)

## Features

- **Pluggable benchmarking**: pass any number of `.exe` files and input sizes; no code changes needed
- **Repeated trials**: runs each program *N* times per input size and averages the wall-clock time to reduce noise
- **Fault tolerant**: failed runs (non-zero exit codes) are logged and excluded from averages instead of crashing the benchmark
- **Console results table**: formatted, aligned summary printed after the run
- **Visualization**: Matplotlib line plot of average runtime vs. input size, saved as a 300 DPI PNG
- **Auto-generated report**: `Report.md` containing the configuration, full C++ source for each program, results table, and embedded plot

## Tech Stack

| Area | Tools |
| --- | --- |
| Orchestration & analysis | Python 3.12+, `subprocess`, `time.perf_counter` |
| Visualization | Matplotlib |
| Benchmarked programs | C++ (STL `vector`) |
| Reporting | Programmatic Markdown generation |

## Project Structure

```
AlgoBench/
├── main.py            # Runs benchmarks, prints table, saves plot
├── markdown.py        # Generates the Markdown report
├── Sample C++ Programs/
│   ├── CountSort.cpp / .exe
│   └── MergeSort.cpp / .exe
└── Results/
    ├── plot.png
    └── Report.md
```

## How It Works

1. The user supplies the executables to compare, the input sizes, and the number of iterations.
2. For every input size, each program is launched as a subprocess and timed with `time.perf_counter()`.
3. Results are averaged per (program, input size) pair and stored in a nested dictionary.
4. The results are rendered as a console table and a Matplotlib plot.
5. `markdown.py` assembles the final report, pulling in each program's `.cpp` source.

## Getting Started

**Prerequisites:** Python 3.12+, `matplotlib`, and a C++ compiler (e.g. `g++`).

```bash
pip install matplotlib

# Compile the programs
g++ "C++ Programs/CountSort.cpp" -o "C++ Programs/CountSort.exe"
g++ "C++ Programs/MergeSort.cpp" -o "C++ Programs/MergeSort.exe"

# Make sure the output folder exists, then run
mkdir Results
python main.py
```

Example prompts:

```
Enter .exe file paths as tuple to run: ("C++ Programs\\CountSort.exe", "C++ Programs\\MergeSort.exe")
Enter input sizes as tuple eg:(100, 300) to run programs on: (2000, 4000, 6000, 8000, 10000)
Enter number of iterations per input size: 10
```

## Sample Results

10 iterations per input size, values are average wall-clock time:

| Input Size | CountSort | MergeSort |
| --- | --- | --- |
| 2,000 | 0.044s | 0.055s |
| 4,000 | 0.104s | 0.050s |
| 6,000 | 0.071s | 0.085s |
| 8,000 | 0.042s | 0.080s |
| 10,000 | 0.072s | 0.082s |

## Skills Demonstrated

Performance benchmarking · experimental design (repeated trials, averaging) · data visualization · automated reporting · subprocess and error handling in Python · analysis of results and measurement limitations