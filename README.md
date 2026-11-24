# AlgoBench

A small Python tool that runs compiled C++ programs across multiple input
sizes, records repeated execution times, calculates summary statistics,
plots the results, and generates a Markdown report.

## Requirements

- Python 3.10+
- Matplotlib
- A C++ compiler (to compile the included programs)

Install Python dependency:

```bash
python -m pip install matplotlib
```

## Setup

1. Compile your C++ programs.
2. Put the resulting executables in `cpp_programs/`.
3. Update the `PROGRAMS` dictionary in `main.py` if your executable names
   differ.
4. Make sure each executable accepts the input size as its first command-line
   argument, for example `MergeSort.exe 4000`.
5. Run:

```bash
python main.py
```

## Output

- `Report.md` - generated Markdown report
- `results/raw_measurements.csv` - individual successful measurements
- `results/benchmark_summary.csv` - mean, median, standard deviation, min/max
- `results/benchmark_plot.png` - runtime plot with standard-deviation error bars

## Important measurement note

The Python timer measures the complete executable process. It includes
process startup, input generation, allocation, the algorithm, and shutdown.
It does not isolate only the sorting function. For algorithm-only timing,
add timing with `std::chrono` around the sorting call inside each C++ program.
