def solve_arithmetic_expressions_compact(input_filepath, output_filepath):
    with open(input_filepath, 'r') as infile, open(output_filepath, 'w') as outfile:
        for line in infile:
            expression = line.strip()
            if not expression:
                outfile.write("\n")
                continue
            try:
                result = eval(expression)
                outfile.write(f"{expression} = {result}\n")
            except Exception as e:
                outfile.write(f"{expression} = Error: {repr(e)}\n")

if __name__ == "__main__":
    Input_file = "expressions.txt"
    Output_file = "results.txt"
    with open(Input_file, 'w') as f:
        expressions = [
            "10 - 2 * 4",
            "12 * 3 + 6",
            "",
            "10 / 2 - 1",
            "(5 + 7) * 2",
            "100 / 0",
            "invalid expression",
            "", 
            "",
            "1 + 1"
        ]
        f.write("\n".join(expressions) + "\n")
    solve_arithmetic_expressions_compact( Input_file,Output_file)
    print(f"Arithmetic expressions solved and results written to '{Output_file}'")