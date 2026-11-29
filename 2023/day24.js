import fs from "fs";
import path from "node:path";

console.time();

const filename = "day24.txt";
// let bounds = { min: 7, max: 27 };
let bounds = { min: 200000000000000, max: 400000000000000 };

let lines = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n")
  .map((row) => {
    let [posStr, velStr] = row.split(" @ ");
    let pos = posStr.split(/,\s+/).map((num) => parseInt(num));
    let vel = velStr.split(/,\s+/).map((num) => parseInt(num));
    return {
      x: pos[0],
      y: pos[1],
      z: pos[2],
      dx: vel[0],
      dy: vel[1],
      dz: vel[2],
      m: vel[1] / vel[0],
      pos,
      vel,
    };
  });

let total = 0;
for (let i = 0; i < lines.length - 1; i++) {
  for (let j = i + 1; j < lines.length; j++) {
    let a = lines[i];
    let b = lines[j];
    let intersection = getIntersection(a, b);
    let intersectionInPast =
      (a.dx > 0 && intersection.x < a.x) ||
      (a.dx < 0 && intersection.x > a.x) ||
      (a.dy > 0 && intersection.y < a.y) ||
      (a.dy < 0 && intersection.y > a.y) ||
      (b.dx > 0 && intersection.x < b.x) ||
      (b.dx < 0 && intersection.x > b.x) ||
      (b.dy > 0 && intersection.y < b.y) ||
      (b.dy < 0 && intersection.y > b.y);
    if (!intersectionInPast && isInBounds(intersection)) {
      total++;
    }
  }
}

console.log(`Part 1: ${total}`);

// independently determine x/dx, y/dy, z/dz


console.timeEnd();

function getIntersection(l1, l2) {
  let xIntersection = (l1.y - l2.y + l2.m * l2.x - l1.m * l1.x) / (l2.m - l1.m);
  let yIntersection = l1.m * (xIntersection - l1.x) + l1.y;
  return { x: xIntersection, y: yIntersection };
}

function isInBounds(point) {
  return (
    point.x >= bounds.min &&
    point.x <= bounds.max &&
    point.y >= bounds.min &&
    point.y <= bounds.max
  );
}
