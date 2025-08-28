import os
from tot.methods.bfs import solve
from tot.tasks.game24 import Game24Task
import argparse

# We use GPT-4 here, as it's better at complex reasoning.
# You can also try 'gpt-3.5-turbo'.
MODEL_NAME = 'gpt-3.5-turbo'

# Initialize the task
task = Game24Task()

# The numbers for the puzzle
numbers = "4 7 8 8"
task.data = [numbers] # Override the task data with the custom numbers

print(f"Solving the Game of 24 for numbers: {numbers}\n")

# Create a mock args object
args = argparse.Namespace()
args.backend = MODEL_NAME
args.temperature = 0.7
args.task = 'game24'
args.naive_run = False
args.prompt_sample = None
args.method_generate = 'propose'
args.method_evaluate = 'value'
args.method_select = 'greedy'
args.n_generate_sample = 1
args.n_evaluate_sample = 1
args.n_select_sample = 1


# Solve the problem using the Tree of Thought method
ys, info = solve(args, task, 0)

# Print the results
if ys:
    print(f"\nFound a solution:\n{ys[0]}")
else:
    print("\nCould not find a solution.")