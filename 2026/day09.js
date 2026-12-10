import fs from "fs";
import path from "node:path";

console.time();

let filename = "day09.txt";
let grid = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n")
  .map((row) => row.split(""));

let dirs = [
  [-1, 0],
  [1, 0],
  [0, -1],
  [0, 1],
];
let opposites = [1, 0, 3, 2];
let dirSettings = [
  {
    connectors: new Set(["|", "F", "7"]),
    blockers: new Set(["-", "L", "J", "#"]),
  },
  {
    connectors: new Set(["|", "L", "J"]),
    blockers: new Set(["-", "F", "7", "#"]),
  },
  {
    connectors: new Set(["-", "L", "F"]),
    blockers: new Set(["|", "J", "7", "#"]),
  },
  {
    connectors: new Set(["-", "J", "7"]),
    blockers: new Set(["|", "F", "L", "#"]),
  },
];
let baseTimes = {
  "#": 0,
  ".": 0,
  "|": 2,
  "-": 3,
  F: 5,
  7: 7,
  L: 11,
  J: 13,
};
let hashCount = grid.flat().filter((char) => char === "#").length;

let gridChanged = true;
while (gridChanged) {
  gridChanged = false;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      if (grid[row][col] !== '.') {
        continue;
      }
      let validPieces = getValidPieces(grid, row, col);
      if (validPieces.size === 1) {
        grid[row][col] = shiftSet(validPieces);
        gridChanged = true;
      }
    }
  }
}

console.log(`Part 1: ${getTime(grid)}`);

const solved = solve(grid) 
if (!solved) {
  throw new Error("grid not solved");
}

console.log(`Part 2: ${getTime(grid)}`);

function solve(grid) {
  let firstUnsolved;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      if (grdi[row][col] === '.') {
        firstUnsolved = [row, col, getValidPieces(grid, row, col)];
        break;
      }
    }
    if (firstUnsolved) break;
  }
  if (!firstUnsolved) {
    throw new Error("oh god oh fuck");
  }
  
  let stack = [firstUnsolved];
  while (stack.length) {
    let curr = stack.pop();
    let row = curr[0];
    let col = curr[1];
    let possibles = curr[2];
    if (row === grid.length - 1 && col === grid[0].length) {
      if (isContinuous(grid)) {
        return true;
      }
      continue;
    }
    if (possibles.size === 0) {
      grid[row][col] = '.';
      continue;
    } else {
      grid[row][col] = shiftSet(possibles);
      stack.push(curr);
      while (grid[row][col] !== '.') {
        col++;
        if (col === grid[0].length) {
          if (row === grid.length - 1) {
            stack.push([row, col, new Set()]);
            break;
          } else {
            col = 0;
            row++;
          }
        }
      }
      stack.push([row, col, getValidPieces(grid, row, col)]);
    }
  }
  return false;
}

function getValidPieces(grid, row, col) {
  let valid = new Set(['|', '-', 'F', 'L', 'J', '7']);
  for (let i = 0; i < dirs.length; i++) {
    let dir = dirs[i];
    let char = grid[row + dir[0]]?.[col + dir[1]] ?? '#';
    let opposite = opposites[i];
    if (dirSettings[i].connectors.has(char)) {
      valid = valid.intersection(dirSettings[opposite].connectors);
    } else if (dirSettings[i].blockers.has(char)) {
      valid = valid.difference(dirSettings[opposite].connectors);
    }
  }
  return valid;
}

function getTime(grid) {
  let time = 0;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      let char = grid[row][col];
      let baseTime = baseTimes[char];
      let posFactor = 1 + row + col * 1000;
      time += baseTime * posFactor;
    }
  }
  return time;
}

function shiftSet(set) {
  for (const value of set) {
    set.delete(value)
    return value
  }
}
