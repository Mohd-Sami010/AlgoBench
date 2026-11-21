import subprocess
import time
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
        "average_time": sum(time_taken) / len(time_taken)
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

# exe_to_run: str = input("Enter .exe file to run: ")
program_exes_to_run = (
    "D:\\Coding\\AlgoBench\\C++ Programs\\MergeSort.exe", 
    "D:\\Coding\\AlgoBench\\C++ Programs\\CountSort.exe",
    "D:\\Coding\\AlgoBench\\C++ Programs\\InsertionSort.exe")

# datasets: tuple = eval(input("Enter data sets as tuple (10, 100, 1000): "))
datasets:tuple = (100, 1000, 10000, 100000)
iterations:int = 3

all_results = {}
for input_size in datasets:
    print("\nRunning program on Input size:", input_size)
    input_results = {}
    for program_exe in program_exes_to_run:

        program_name = program_exe.split("\\")[-1].split(".")[0]
        print("\nExecuting for", program_name)

        input_results[program_name] = run_program(input_size, iterations, program_exe)
    all_results[input_size] = input_results

# json_data = json.dumps(all_results, indent=4)
# print(json_data)
# json.dump(all_results, open("format.json", "w"), indent=4)
print("Done")

draw_table(all_results)