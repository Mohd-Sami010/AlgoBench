def make_markdown_file(program_exes:tuple, input_sets:tuple, iterations:int, all_results:dict, ):
    print("Generating report...")
    contents = []
    program_names = [program.split("\\")[-1].split(".")[0] for program in program_exes]

    Title = "# Analysis Report\n"
    contents.append(Title)

    # Body
    body_str = "## Comparision information"
    body_str += "\n### Programs to compare:\n"
    body_str += "* " + str(program_names).replace("[", "").replace("]", "").replace("'", "").replace(",", "\n*")
    body_str += "\n### Input sets:\n* " + str(input_sets).replace("(", "").replace(")", "").replace(",", "\n*")
    body_str += f"\n### Number of Iterations per Input size: {iterations}\n"

    contents.append(body_str)

    # Writing C++ Code in md file
    contents.append("## Programs\n")
    for program in program_exes:
        program_code_file = program.replace(".exe", ".cpp")
        code = open(program_code_file, "r").read()
        contents.append(f"### {program.split("\\")[-1].split(".")[0]}\n")
        contents.append("```c++\n" + code + "\n```\n")

    # Writing result Table
    contents.append("## Results\n")

    table_str = "| Input Size"
    for program in program_names:
        table_str += f" | {program} (avg. time)"
    table_str += " |\n"
    table_str += ("| --- " * (len(program_exes) +1)) + " |\n"

    for input_size in all_results:
        table_str += f"| {input_size} "
        for program in all_results[input_size]:
            table_str += f"| {all_results[input_size][program]["average_time"]:.3f}s "
        table_str += "|\n"

    contents.append(table_str)

    # Adding plot
    contents.append("## Plot\n![Plot](plot.png)\n")

    file = open("Results\\Report.md", "w")
    file.writelines(contents)
    file.close()

    print("Report saved at Results\\Report.md")