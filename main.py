import subprocess
import time
import json

def run_program(input_size, iterations, program_exe):
    print(f"\nRunning on input size: {d}")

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
    NUM_OF_PROGRAMS = len(all_results)
    SPACE_TAKEN_BY_COLUMNS = (NUM_OF_PROGRAMS+1) * COLUMN_WIDTH + NUM_OF_PROGRAMS

    print("\nRESULTS")
    print(f"+{"-"* SPACE_TAKEN_BY_COLUMNS}+")
    print(f"|{"Input size":^{COLUMN_WIDTH}}|{"Avg Time taken(s)":^{COLUMN_WIDTH * NUM_OF_PROGRAMS+(NUM_OF_PROGRAMS-1)}}|")
    
    print(f"|{" "*COLUMN_WIDTH}|", end = "")
    for program_name in all_results:
        print(f"{program_name:^{COLUMN_WIDTH}}|", end="")

    print(f"\n+{"-"*SPACE_TAKEN_BY_COLUMNS}+")

    print("+", "-"*(2 * COLUMN_WIDTH + 1),"+", sep="")

# exe_to_run: str = input("Enter .exe file to run: ")
program_exes_to_run = (
    "D:\\Coding\\AlgoBench\\C++ Programs\\MergeSort.exe", 
    "D:\\Coding\\AlgoBench\\C++ Programs\\CountSort.exe",
    "D:\\Coding\\AlgoBench\\C++ Programs\\InsertionSort.exe")

# datasets: tuple = eval(input("Enter data sets as tuple (10, 100, 1000): "))
datasets:tuple = (100, 1000, 10000)
iterations:int = 5

all_results = {}
for program_exe in program_exes_to_run:
    program_name = program_exe.split("\\")[-1].split(".")[0]
    print("\nExecuting for", program_name)
    program_results = {}
    for d in datasets:
        program_results[d] = run_program(d, iterations, program_exe)
    all_results[program_name] = program_results
json_data = json.dumps(all_results, indent=4)
print(json_data)
print("Done")

draw_table(all_results)