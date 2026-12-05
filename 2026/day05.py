import time
import re
from input_helpers import readlines

def main():
    filename = 'day05.txt'
    lines = readlines(filename)
    labels = re.findall(r"\[(.*?)\]", lines[0])
    buttons = [Button(label) for label in labels]
    numbers = set()
    for i in range(len(buttons)):
        for j in range(len(buttons)):
            for k in range(len(buttons)):
                display = 0
                display = buttons[i].push(display)
                display = buttons[j].push(display)
                display = buttons[k].push(display)
                numbers.add(display)
                
    print(f"Part 1: {sum(numbers)}")
                
                
class Button:
    def __init__(self, label:str):
        if len(label) == 1:
            self.op = self.append
            self.val = int(label)
        elif label.startswith('*'):
            self.op = self.mul
            self.val = int(label[1:])
        elif label.startswith('/'):
            self.op = self.div
            self.val = int(label[1:])
        elif '->' in label:
            self.op = self.replace
            self.val = int(label[3])
            self.rep_val = label[0]
        elif label == 'oct':
            self.op = self.to_octal
        elif label == 'bksp':
            self.op = self.bksp

    def push(self, display) -> int:
        return self.op(display)
    
    def append(self, display) -> int:
        return display * 10 + self.val
    
    def mul(self, display) -> int:
        return display * self.val
    
    def div(self, display) -> int:
        return display // self.val
    
    def replace(self, display):
        disp_str = str(display)
        rep = disp_str.replace(self.rep_val, str(self.val))
        return int(rep)
    
    def to_octal(self, display):
        return int(oct(display)[2:])
    
    def bksp(self, display):
        return display // 10
    
    

if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")