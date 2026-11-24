import subprocess
import time
import matplotlib.pyplot as plt
import json

def run_program(input_size, iterations, program_exe):
    print(f"\nRunning on input size: {input_size}")

    program_outputs = []
    time_taken = []
    for i in range(iterations):
        print(f"Iteration {i+1}...")
        start = time.perf_counter()
        output = subprocess.run(program_exe + f" {input_size}", capture_output=True, text=True)
        end = time.perf_counter()
        if output.returncode != 0:
            print(f"Exception occured on input {input_size}:", output.stderr)
            continue

        t = end - start
        program_outputs.append(output.stdout)
        time_taken.append(t)

    return {
        # "outputs": program_outputs,
        "time_taken": time_taken, 
        "average_time": (sum(time_taken) / len(time_taken)) if len(time_taken) >0 else 0
        }

def draw_table(all_results):
    COLUMN_WIDTH = 15
    NUM_OF_PROGRAMS = len(next(iter(all_results.values())))
    SPACE_TAKEN_BY_COLUMNS = (NUM_OF_PROGRAMS+1) * COLUMN_WIDTH + NUM_OF_PROGRAMS

    print("\nRESULTS")
    print("+", "-"*SPACE_TAKEN_BY_COLUMNS,"+", sep="")
    print(f"|{"Input size":^{COLUMN_WIDTH}}|{"Avg Time taken(s)":^{COLUMN_WIDTH * NUM_OF_PROGRAMS+(NUM_OF_PROGRAMS-1)}}|")
    
    print(f"|{" "*COLUMN_WIDTH}|", end = "")
    for input_size in all_results:
        for program_name in all_results[input_size]:
            print(f"{program_name:^{COLUMN_WIDTH}}|", end="")
        break;

    print(f"\n+{"-"*SPACE_TAKEN_BY_COLUMNS}+")

    # Values
    for input_size in all_results:
        print(f"|{input_size:{COLUMN_WIDTH}}", end="|")
        for program_name in all_results[input_size]:
            print(f"{all_results[input_size][program_name]["average_time"]:{COLUMN_WIDTH}.3f}", end="|")
        print()

    print("+", "-"*SPACE_TAKEN_BY_COLUMNS,"+", sep="")

def generate_plot(all_results:dict):
    data_sizes = list(all_results.keys())
    program_times = {}
    for input_size in all_results:
        for program in all_results[input_size]:
            try:
                program_times[program].append(all_results[input_size][program]["average_time"])
            except:
                program_times[program] = [all_results[input_size][program]["average_time"]]

    for program in program_times:
        plt.plot(data_sizes, program_times[program], marker="o", label = program)

    plt.title("Algorithm Performances")
    plt.xlabel("Input Sizes")
    plt.ylabel("Avg time (sec)")
    plt.legend(loc = "upper left")
    plt.grid(True, linestyle="--", alpha=0.6)

    plt.savefig("Results\\plot.png", dpi = 300, bbox_inches = "tight")
    # plt.show()


# exe_to_run: str = input("Enter .exe file to run: ")
program_exes_to_run = (
    "D:\\Coding\\AlgoBench\\C++ Programs\\MergeSort.exe", 
    "D:\\Coding\\AlgoBench\\C++ Programs\\CountSort.exe",
    # "D:\\Coding\\AlgoBench\\C++ Programs\\InsertionSort.exe"
    )

# datasets: tuple = eval(input("Enter data sets as tuple (10, 100, 1000): "))
input_sets:tuple = (4000, 8000, 12000, 16000)
iterations:int = 10

all_results = {}
for input_size in input_sets:
    print("\nRunning program on Input size:", input_size)
    input_results = {}
    for program_exe in program_exes_to_run:

        program_name = program_exe.split("\\")[-1].split(".")[0]
        print("\nExecuting for", program_name)

        input_results[program_name] = run_program(input_size, iterations, program_exe)
    all_results[input_size] = input_results

print("Done")

draw_table(all_results)
generate_plot(all_results)

import markdown
markdown.make_markdown_file(program_exes_to_run, input_sets,iterations, all_results)