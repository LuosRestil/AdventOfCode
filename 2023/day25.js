import fs from "fs";
import path from "node:path";

console.time();

const filename = "day25.txt";

let lines = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n");

let components = new Set();
for (let line of lines) {
  let lr = line.split(": ");
  let l = lr[0];
  let r = lr[1].split(' ');
  components.add(l);
  for (let comp of r) {
    components.add(comp);
  }
}
let combinations = [];

for (let i = 0; i < combinations.length - 2; i++) {
  for (let j = i + 1; j < combinations.length - 1; j++) {
    for (let k = j + 1; k < combinations.length; k++) {
      // copy map, remove connections
    }
  }
}

let total = 0;
for (let i = 0; i < combinations; i++) {
  total++;
}
console.log(total);

console.timeEnd();
