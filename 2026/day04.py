import time
from input_helpers import readlines

def main():
    filename = 'day04.txt'
    barcodes = readlines(filename)
    total = 0
    for barcode in barcodes:
        min_inst = get_min_instructions(barcode)
        total += min_inst
    
    print(f'Part 1: {total}')
    print(f'Part 2: {get_min_instructions(''.join(barcodes))}')
    
    
def get_min_instructions(barcode: str):
    for chunk_size in range(1, len(barcode)):
        if is_valid_chunk_size(barcode, chunk_size):
            return chunk_size
    return len(barcode)
        
                    
def is_valid_chunk_size(barcode, chunk_size):
    chunk = list(barcode[:chunk_size])
    for i in range(chunk_size, len(barcode), chunk_size):
        chunk_2 = barcode[i : i + chunk_size]
        for j in range(len(chunk_2)):
            if chunk[j] != chunk_2[j]:
                if chunk[j] == '?':
                    chunk[j] = chunk_2[j]
                elif chunk_2[j] != '?':
                    return False
    return True


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")