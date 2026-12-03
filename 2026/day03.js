import fs from "fs";
import path from "node:path";

console.time();

let filename = "day03.txt";
let grid = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n");

let straight = 0;
let angled = 0;
for (let row = 0; row < grid.length - 1; row++) {
  for (let col = 0; col < grid[0].length - 1; col++) {
    let char = grid[row][col];
    if (char !== "#") continue;
    let maxDim = Math.min(grid.length - row, grid[0].length - col);
    for (let i = 1; i < maxDim; i++) {
      let a = grid[row][col + i];
      let b = grid[row + i][col + i];
      let c = grid[row + i][col];
      if (a === "#" && b == "#" && c == "#") {
        straight++;
      }
    }
    maxDim = Math.max(grid.length - row, grid[0].length - col);
    for (let i = 1; i < maxDim; i++) {
      for (let j = 1; j < maxDim; j++) {
        let a = [row + i, col + j];
        let b = [a[0] + j, a[1] - i];
        let c = [b[0] - i, b[1] - j];
        let points = [a, b, c];
        if (points.every((point) => grid[point[0]]?.[point[1]] === "#")) {
          angled++;
        }
      }
    }
  }
}

console.log(`Part 1: ${straight}`);
console.log(`Part 2: ${straight + angled}`);

console.timeEnd();
