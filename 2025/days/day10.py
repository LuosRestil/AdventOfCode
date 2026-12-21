import time
import z3

def main():
    infile = open('../inputs/day10.txt', 'r')
    lines = infile.read().splitlines()
    infile.close()
    machines = [Machine(line) for line in lines]

    total = 0
    for machine in machines:
        # print(machine.buttons, machine.joltage)
        s = z3.Optimize()
        vars = [z3.Int(str(i)) for i in range(len(machine.buttons))]
        for var in vars:
            s.add(var >= z3.IntVal(0))
        # print(f'{len(vars)} vars, {vars}')
        for i, num in enumerate(machine.joltage):
            relevant = [vars[j] for j in range(len(machine.buttons)) if i in machine.buttons[j]]
            # print(relevant)
            s.add(z3.Sum(relevant) == z3.IntVal(num))
        s.minimize(sum(var for var in vars))
        result = s.check()
        if result == z3.sat:
            model = s.model()
            for var in model:
                # print(var, model[var])
                total += model[var].as_long() # type: ignore
        else:
            print('oh god oh no')
    print(total)
        
    """
    (1,3) (2,3,4) (0,2,3) (0,1,2) (2,3)
    {37,24,60,50,16}

    a = button 0 presses
    b = button 1 presses
    etc.
    
    c + d = 37
    a + d = 24
    b + c + d + e = 60
    a + b + c + e = 50
    b = 16
    """
    

    
class Machine:
    def __init__(self, init_str: str):
        components = init_str.split(' ')
        self.lights = components[0][1:-1]
        self.buttons = [[int(num) for num in button[1:-1].split(',')] for button in components[1:-1]]
        self.joltage = [int(num) for num in components[-1][1:-1].split(',')]


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")


