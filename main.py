import os

line = "On day one, write down what 'done' means before you start; future you is a stranger with your password."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
print(line)
