import json

file_name = "train_v3.jsonl"

total = 0
empty_instruction = 0
empty_output = 0
duplicates = 0

instructions = set()

with open(file_name, "r", encoding="utf-8") as file:
    for line in file:
        total += 1

        data = json.loads(line)

        instruction = data["instruction"].strip()
        output = data["output"].strip()

        if instruction == "":
            empty_instruction += 1

        if output == "":
            empty_output += 1

        if instruction in instructions:
            duplicates += 1
        else:
            instructions.add(instruction)

print("Validation Report")
print("-------------------------")
print("Total Examples     :", total)
print("Empty Instructions :", empty_instruction)
print("Empty Outputs      :", empty_output)
print("Duplicate Questions:", duplicates)

if empty_instruction == 0 and empty_output == 0 and duplicates == 0:
    print("\nDataset validation passed.")
else:
    print("\nDataset validation failed.")