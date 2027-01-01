import fs from "fs";
import path from "node:path";

console.time();

const filename = "day25.txt";

let lines = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n");

let graph = {};
for (let line of lines) {
  let lr = line.split(": ");
  let l = lr[0];
  let r = lr[1].split(" ");
  if (!graph[l]) graph[l] = [];
  for (let comp of r) {
    if (!graph[comp]) graph[comp] = [];
    graph[l].push(comp);
    graph[comp].push(l);
  }
}
for (let key in graph) {
  graph[key].sort();
}

let connections = new Set();
for (let key in graph) {
  for (let connection of graph[key]) {
    let connStr = [key,connection].toSorted().join(':');
    connections.add(connStr);
  }
}
console.log(connections.size, connections.size ** 3);

let total = 0;
for (let i = 0; i < connections.size ** 3; i++) {
  total++;
}
console.log('done');

console.timeEnd();
