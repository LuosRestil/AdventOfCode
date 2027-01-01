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

let keys = Object.keys(graph);
let uniqueConnections = new Set();
for (let key in graph) {
  for (let neighbor of graph[key]) {
    uniqueConnections.add([key, neighbor].toSorted().join(":"));
  }
}
let connections = [...uniqueConnections].map((conn) => conn.split(":"));

let toCut = findConnectionsToCut();

let sizes = new Set();
for (let key of keys) {
  sizes.add(
    bfs(key, {
      [connections[toCut[0]][0]]: connections[toCut[0]][1],
      [connections[toCut[1]][0]]: connections[toCut[1]][1],
      [connections[toCut[2]][0]]: connections[toCut[2]][1],
    }),
  );
}
sizes = [...sizes];
console.log(sizes[0] * sizes[1]);

function findConnectionsToCut() {
  for (let i = 0; i < connections.length - 2; i++) {
    for (let j = i + 1; j < connections.length - 1; j++) {
      for (let k = j + 1; k < connections.length; k++) {
        let groupSize = bfs(keys[0], {
          [connections[i][0]]: connections[i][1],
          [connections[j][0]]: connections[j][1],
          [connections[k][0]]: connections[k][1],
        });
        if (groupSize !== keys.length) {
          return [i, j, k];
        }
      }
    }
  }
}

console.timeEnd();

function bfs(start, toSkip) {
  let queue = [start];
  let seen = new Set([start]);
  while (queue.length) {
    let curr = queue.pop();
    for (let connection of graph[curr]) {
      if (
        toSkip[curr] === connection ||
        toSkip[connection] === curr ||
        seen.has(connection)
      )
        continue;
      queue.push(connection);
      seen.add(connection);
    }
  }
  return seen.size;
}
