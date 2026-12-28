import fs from "fs";
import path from "node:path";

console.time();

const filename = "day18sample.txt";

const input = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n");
let dirs = [
  { x: 1, y: 0 },
  { x: 0, y: 1 },
  { x: -1, y: 0 },
  { x: 0, y: -1 },
];
let curr = { x: 0, y: 0 };
const segments = [];
for (let line of input) {
  let dist = parseInt(line.slice(line.length - 7, line.length - 2), 16);
  let dirIdx = parseInt(line.at(-2));
  let dir = dirs[dirIdx];
  let next = { x: curr.x + dir.x * dist, y: curr.y + dir.y * dist };
  segments.push({ from: curr, to: next, outer: true, dirIdx });
  curr = next;
}

for (let segment of segments) {
  for (let other of segments) {
    if (segment === other) continue;
    if (Math.abs(segment.dirIdx - other.dirIdx) % 2 === 0) continue;

    if (segment.dirIdx === 0) {
      if (
        other.from.x > segment.to.x &&
        isBetween(segment.to.y, other.from.y, other.to.y)
      ) {
        segments.push({
          from: segment.to,
          to: { x: other.from.x, y: segment.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        });
        if (other.outer) break;
      }
    } else if (segment.dirIdx === 2) {
      if (
        other.from.x < segment.to.x &&
        isBetween(segment.to.y, other.from.y, other.to.y)
      ) {
        segments.push({
          from: segment.to,
          to: { x: other.from.x, y: segment.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        });
        if (other.outer) break;
      }
    } else if (segment.dirIdx === 1) {
      if (
        other.from.y > segment.to.y &&
        isBetween(segment.to.x, other.from.x, other.to.x)
      ) {
        segments.push({
          from: segment.to,
          to: { x: segment.to.x, y: other.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        });
        if (other.outer) break;
      }
    } else if (segment.dirIdx === 3) {
      if (
        other.from.y < segment.to.y &&
        isBetween(segment.to.x, other.from.x, other.to.x)
      ) {
        segments.push({
          from: segment.to,
          to: { x: segment.to.x, y: other.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        });
        if (other.outer) break;
      }
    }
  }
}

function isBetween(x, a, b) {
  let min = Math.min(a, b);
  let max = min === a ? b : a;
  return x > min && x < max;
}

console.timeEnd();
