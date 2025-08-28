import os
from tot.methods.bfs import solve
from tot.tasks.game24 import Game24Task
import argparse

class LogicPuzzleTask(Game24Task):
    def __init__(self):
        super().__init__()
        self.data = ["Alice Bob Charlie teacher doctor engineer"]
        
    def get_input(self, idx):
        return (
            "Three people: Alice, Bob, Charlie. Professions: teacher, doctor, engineer. "
            "Constraints: Alice is not the teacher. Bob is not the doctor. "
            "The engineer is the tallest. Charlie is shorter than the doctor. "
            "Figure out who has which profession."
        )
    
    @staticmethod
    def standard_prompt_wrap(x: str, y: str='') -> str:
        return (
            f"Solve this logic puzzle step by step:\n\n"
            f"{x}\n\n"
            f"First, list all constraints.\n"
            f"Second, make deductions from each constraint.\n"
            f"Third, combine the deductions to solve the puzzle.\n"
            f"Finally, provide your answer in the format:\n"
            f"Alice: [profession]\nBob: [profession]\nCharlie: [profession]\n\n"
            f"Reasoning:"
        )
    
    @staticmethod
    def propose_prompt_wrap(x: str, y: str='') -> str:
        return (
            f"Logic Puzzle: {x}\n\n"
            f"Current reasoning: {y}\n\n"
            f"Generate the next logical step in solving this puzzle.\n\n"
            f"Next step:"
        )
    
    @staticmethod
    def value_prompt_wrap(x: str, y: str) -> str:
        return (
            f"Evaluate this reasoning for the logic puzzle:\n\n"
            f"Puzzle: {x}\n\n"
            f"Reasoning: {y}\n\n"
            f"Rate how likely this is to lead to the correct solution (0-1):"
        )
        
    def test_output(self, idx, output):
        return True

MODEL_NAME = 'gpt-3.5-turbo'

# Initialize the task
task = LogicPuzzleTask()

print("Solving Logic Puzzle with Tree of Thoughts:\n")
print(task.get_input(0) + "\n")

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