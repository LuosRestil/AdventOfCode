import { readlines } from "../utils.js";

console.time();

let lines = readlines("day01.txt").map((num) => parseInt(num));
let inventory = {};
for (let line of lines) {
  if (!inventory[line]) inventory[line] = 0;
  inventory[line]++;
}
let entries = Object.entries(inventory).toSorted((a, b) => a[1] - b[1]);
let p1 = entries
  .slice(entries.length - 3)
  .map((entry) => entry[0])
  .reduce((acc, curr) => acc * curr, 1);
let p2 = entries
  .slice(0, 3)
  .map((entry) => entry[0])
  .reduce((acc, curr) => acc * curr, 1);
console.log(`Part 1: ${p1}`);
console.log(`Part 2: ${p2}`);

console.timeEnd();
