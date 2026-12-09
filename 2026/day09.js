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
        grid[row][col] = validPieces
      }
    }
  }
}

function shiftSet(set) {
  for (const value of set) {
    set.delete(value)
    return value
  }
}
