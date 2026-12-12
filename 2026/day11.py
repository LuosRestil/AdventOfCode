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
    # print( f'Part 2: {count_valid_solutions(2026, instructions[::-1], 0, {})}')
    # count_valid_solutions much too slow for actual input
    # TODO consider finding ranges of values that are possible at each split

    buckets = [Bucket(-math.inf, math.inf)]
    for instruction in instructions:
        if instruction.cond_type == ConditionType.LT:
            instruction.cond_val = cast(int, instruction.cond_val)
            # find the bucket to split
            # copy it
            # update both buckets start/end
            for bucket in buckets:
                if bucket.end <= instruction.cond_val: 
                    copy = bucket.copy()
                    bucket.end = instruction.cond_val - 1 
                    copy.start = instruction.cond_val
                    buckets.append(copy)
                    break
        elif instruction.cond_type == ConditionType.GT:
            instruction.cond_val = cast(int, instruction.cond_val)
            for bucket in buckets:
                if bucket.end >= instruction.cond_val:
                    copy = bucket.copy()
                    bucket.end = instruction.cond_val
                    copy.start = instruction.cond_val + 1
                    buckets.append(copy)
                    break
        buckets.sort(key=lambda bucket: bucket.start)
        print(buckets)
        print("*****")
    for bucket in buckets: print(bucket)
                    
            
    """
    -inf -> inf
    -inf -> 459, 460 -> inf
    -inf -> 459, 
    """
    
                    


    
class Bucket:
    def __init__(self, start, end):
        self.start = start
        self.end = end
    
    def copy(self):
        return Bucket(self.start, self.end)
    
    def __repr__(self):
        return f'<{self.start}, {self.end}>'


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


def solve(target: int, inst_type: InstructionType, val: int) -> int:
    if inst_type == InstructionType.ACC_PLUS:
        return target - val
    elif inst_type == InstructionType.MINUS_ACC:
        return val - target
    
    
def count_valid_solutions(target, instructions: list[Instruction], inst_idx: int, memo: dict[tuple[int, int], int]) -> int:
    if inst_idx == len(instructions):
        return 1

    key = (target, inst_idx)
    if key in memo:
        print('cache hit!')
        return memo[key]

    inst = instructions[inst_idx]
    solution = solve(target, inst.type, inst.val)
    if inst.cond_type == None or inst.cond_val == None:
        memo[key] = count_valid_solutions(
            solution, instructions, inst_idx + 1, memo)
        return memo[key]
    else:
        total = 0
        if meets(inst.cond_type, solution, inst.cond_val):
            total += count_valid_solutions(solution, instructions, inst_idx + 1, memo)
        if opposes(inst.cond_type, target, inst.cond_val):
            total += count_valid_solutions(target, instructions, inst_idx + 1, memo)
        memo[key] = total
        return memo[key]


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
