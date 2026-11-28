import fs from "fs";
import path from "node:path";

console.time();

const filename = "day23.txt";

let grid = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n")
  .map((row) => row.split(""));

let dirs = [
  [-1, 0],
  [1, 0],
  [0, -1],
  [0, 1],
  [0, 0],
];
let slides = {
  "^": 0,
  v: 1,
  "<": 2,
  ">": 3,
  ".": 4,
};

console.log(`Part 1: ${getLongestPath1(0, 1, null, grid, {})}`);

let graph = createGraph(grid);
console.log(
  `Part 2: ${getLongestPath2(keyify([0, 1]), keyify([grid.length - 1, grid[0].length - 2]), graph, [keyify([0, 1])], 0, {})}`,
);

console.timeEnd();

function createGraph(grid) {
  let nodes = {};
  let queue = [keyify([0, 1])];
  let seen = new Set();
  while (queue.length) {
    let curr = queue
      .pop()
      .split(":")
      .map((num) => parseInt(num));
    for (let i = 0; i < 4; i++) {
      connect(curr, grid, nodes, queue, seen);
    }
  }
  return nodes;
}

function connect(pos, grid, nodes, queue, seen) {
  let posKey = keyify(pos);
  seen.add(posKey);
  if (!nodes[posKey]) {
    nodes[posKey] = {};
  }
  let neighbors = getNeighbors(pos, null, grid);
  for (let neighbor of neighbors) {
    let steps = 1;
    let curr = [neighbor[0], neighbor[1]];
    let prev = [pos[0], pos[1]];
    while (true) {
      let neighbors = getNeighbors(curr, prev, grid);
      if (neighbors.length === 1) {
        prev = curr;
        curr = neighbors[0];
        steps++;
      } else {
        let nodeKey = keyify(curr);
        if (!queue.includes(nodeKey) && !seen.has(nodeKey)) {
          queue.push(nodeKey);
        }
        if (!nodes[nodeKey]) {
          nodes[nodeKey] = {};
        }
        nodes[nodeKey][posKey] = steps;
        nodes[posKey][nodeKey] = steps;
        break;
      }
    }
  }
}

function keyify(pos) {
  return `${pos[0]}:${pos[1]}`;
}

function getLongestPath1(row, col, from, grid, memo) {
  if (memo[row]?.[col]) {
    return memo[row][col];
  }

  let prev = from;
  let curr = [row, col];
  let steps = 0;
  while (curr[0] !== grid.length || curr[1] !== grid[0].length - 2) {
    let next = getNext1(curr, prev, grid);
    if (next.length === 1) {
      prev = curr;
      curr = next[0];
      steps++;
    } else {
      let longest = 0;
      for (let n of next) {
        let path = getLongestPath1(n[0], n[1], prev, grid, memo) + 1;
        if (path > longest) {
          longest = path;
        }
      }
      if (!memo[row]) memo[row] = {};
      memo[row][col] = longest + steps;
      return memo[row][col];
    }
  }
}

function getNext1(pos, prev, grid) {
  if (grid[pos[0]][pos[1]] !== ".") {
    let forcedDir = dirs[slides[grid[pos[0]][pos[1]]]];
    return [[pos[0] + forcedDir[0], pos[1] + forcedDir[1]]];
  }

  let neighbors = [];
  for (let i = 0; i < 4; i++) {
    let dir = dirs[i];
    let neighbor = [pos[0] + dir[0], pos[1] + dir[1]];
    if (neighbor[0] === prev?.[0] && neighbor[1] === prev?.[1]) continue;

    let char = grid[neighbor[0]]?.[neighbor[1]];
    if (!char || char === "#") continue;

    let forcedDir = dirs[slides[char]];
    let forcedNext = [neighbor[0] + forcedDir[0], neighbor[1] + forcedDir[1]];
    if (forcedNext[0] === pos[0] && forcedNext[1] === pos[1]) continue;

    neighbors.push(neighbor);
  }
  return neighbors;
}

function getNeighbors(pos, prev, grid) {
  let neighbors = [];
  for (let i = 0; i < 4; i++) {
    let dir = dirs[i];
    let neighbor = [pos[0] + dir[0], pos[1] + dir[1]];
    if (neighbor[0] === prev?.[0] && neighbor[1] === prev?.[1]) continue;

    let char = grid[neighbor[0]]?.[neighbor[1]];
    if (!char || char === "#") continue;

    neighbors.push(neighbor);
  }
  return neighbors;
}

function getLongestPath2(key, destinationKey, graph, seen, cost, memo) {
  if (key === destinationKey) return cost;
  let longest = 0;
  for (let neighborKey of Object.keys(graph[key])) {
    if (!seen.includes(neighborKey)) {
      let legCost = getLongestPath2(
        neighborKey,
        destinationKey,
        graph,
        seen.concat(neighborKey),
        cost + graph[key][neighborKey],
        memo,
      );
      if (legCost > longest) {
        longest = legCost;
      }
    }
  }
  return longest;
}
