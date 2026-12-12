import time
import math
from enum import Enum
from typing import cast
from input_helpers import readlines


def main():
    filename = 'day11sample.txt'
    lines = readlines(filename)
    instructions = [Instruction(line) for line in lines]
    acc = 2026
    for inst in instructions:
        acc = inst.execute(acc)
    print(f'Part 1: {acc}')

    valid_solutions = get_valid_solutions(2026, instructions)
    print(f'Part 2: {sum(range.end - range.start + 1 for range in valid_solutions)}')


class InstructionType(Enum):
    ACC_PLUS = 1,
    MINUS_ACC = 2


class ConditionType(Enum):
    GT = 1,
    LT = 2


class Instruction:
    def __init__(self, src):
        self.parse(src)

    def parse(self, src):
        words = src.split()[2:]
        if words[0] == 'acc':
            self.type = InstructionType.ACC_PLUS
            self.val = int(words[2])
        else:
            self.type = InstructionType.MINUS_ACC
            self.val = int(words[0])
        if len(words) > 3:
            symbol = words[5]
            if symbol == '>':
                self.cond_type = ConditionType.GT
            else:
                self.cond_type = ConditionType.LT
            self.cond_val = int(words[6])
        else:
            self.cond_type = None
            self.cond_val = None

    def execute(self, acc):
        if (
            self.cond_type == ConditionType.GT and acc <= self.cond_val or
            self.cond_type == ConditionType.LT and acc >= self.cond_val
        ):
            return acc

        if self.type == InstructionType.ACC_PLUS:
            return acc + self.val
        elif self.type == InstructionType.MINUS_ACC:
            return self.val - acc


class Range:
    def __init__(self, start, end):
        self.start = start
        self.end = end


def meets(cond_type: ConditionType, val: int, cond_val: int) -> bool:
    if cond_type == ConditionType.GT:
        return val > cond_val
    elif cond_type == ConditionType.LT:
        return val < cond_val


def opposes(cond_type: ConditionType, val: int, cond_val: int) -> bool:
    if cond_type == ConditionType.GT:
        return val <= cond_val
    elif cond_type == ConditionType.LT:
        return val >= cond_val


def solve(target: int, instruction: Instruction) -> int:
    if instruction.type == InstructionType.ACC_PLUS:
        return target - instruction.val
    elif instruction.type == InstructionType.MINUS_ACC:
        return instruction.val - target
    else:
        raise Exception("oh god oh no")


def solve_range(range: Range, instruction: Instruction) -> list[Range]:
    if instruction.cond_type == None:
        return [Range(solve(range.start, instruction), solve(range.end, instruction))]
    else:
        # handle ifs
        return []


def get_valid_solutions(target, instructions: list[Instruction]) -> list[Range]:
    ranges: list[Range] = [Range(target, target)]
    for instruction in instructions[::-1]:
        step_ranges = []
        for r in ranges:
            solutions = solve_range(r, instruction)
            step_ranges += solutions
        ranges = step_ranges
    return ranges


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
