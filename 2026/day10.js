import fs from "fs";
import path from "node:path";

console.time();

let filename = "day10.txt";
let text = fs.readFileSync(
  path.join(import.meta.dirname, "inputs", filename),
  "utf-8",
);
let regionGrids = text
  .split("\n\n")
  .map((chunk) => chunk.split("\n").map((row) => row.split("")));

let regions = [];
let p1Ans = 1;
for (let i = 0; i < regionGrids.length; i++) {
  let dists = {};
  let bots = [];
  let dests = [];
  let grid = regionGrids[i];
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      let pos = [row, col];
      let char = grid[row][col];
      if (char !== "#") {
        let [cost, dest] = bfs(pos, grid);
        dists[keyify(pos)] = cost;
        if (char === "@") {
          bots.push(pos);
          grid[row][col] = ".";
          dests.push(dest);
        }
      }
    }
  }
  let total = bots
    .map((bot) => dists[keyify(bot)])
    .reduce((acc, curr) => acc + curr, 0);
  p1Ans *= total;
  regions.push({ grid, bots, dests, dists });
}

console.log(`Part 1: ${p1Ans}`);

let dirs = [
  [1, 0],
  [-1, 0],
  [0, 1],
  [0, -1],
];
let p2Ans = 1;
for (let region of regions) {
  let steps = aStar(region);
  console.log(steps);
  p2Ans *= steps;
}
console.log(`Part 2: ${p2Ans}`);

console.timeEnd();

function aStar(region) {
  let grid = region.grid;
  let dests = region.dests;
  let dists = region.dists;

  let openSet = [{ bots: region.bots, cost: 0, heuristic: getMaxDist(region.bots, dists) }];
  let closedSet = new Set();

  while (openSet.length) {
    let winnerIdx;
    let winnerTotal = Infinity;
    let winnerHeuristic = Infinity;
    for (let i = 0; i < openSet.length; i++) {
      let candidate = openSet[i];
      let total = candidate.heuristic + candidate.cost;
      if (total < winnerTotal || (total === winnerTotal && candidate.heuristic < winnerHeuristic)) {
        winnerIdx = i;
        winnerTotal = total;
        winnerHeuristic = candidate.heuristic;
      }
    }
    if (winnerIdx === undefined) throw new Error("oh god oh no");

    let curr = openSet.splice(winnerIdx, 1)[0];
    let bots = curr.bots;
    let cost = curr.cost;
    let nextCost = cost + 1;

    if (areEqual(bots, dests)) {
      return cost;
    }
    closedSet.add(keyify(bots.flat()));

    for (let dir of dirs) {
      let neighborBots = [];
      for (let bot of bots) {
        let next = [bot[0] + dir[0], bot[1] + dir[1]];
        let toPush = next;
        if (grid[next[0]][next[1]] === "#") {
          toPush = bot;
        }
        neighborBots.push(toPush);
      }
      if (closedSet.has(keyify(neighborBots.flat()))) {
        continue;
      }
      let existing = openSet.find((el) => areEqual(el.bots, neighborBots));
      if (existing) {
        if (nextCost < existing.cost) {
          existing.cost = nextCost;
        }
      } else {
        openSet.push({ bots: neighborBots, cost: nextCost, heuristic: getMaxDist(neighborBots, dists) });
      }
    }
  }

  return -1;
}

function areEqual(posArrA, posArrB) {
  for (let i = 0; i < posArrA.length; i++) {
    let a = posArrA[i];
    let b = posArrB[i];
    if (a[0] !== b[0] || a[1] !== b[1]) {
      return false;
    }
  }
  return true;
}

function getMaxDist(bots, dists) {
  let maxDist = 0;
  for (let bot of bots) {
    let dist = dists[keyify(bot)];
    if (dist > maxDist) {
      maxDist = dist;
    }
  }
  return maxDist;
}

function bfs(pos, grid) {
  let queue = [{ pos, cost: 0 }];
  let seen = new Set([keyify(pos)]);
  while (queue.length) {
    let curr = queue.shift();
    let pos = curr.pos;
    let cost = curr.cost;
    let char = grid[pos[0]][pos[1]];
    if (char === "S") {
      return [cost, pos];
    }
    let neighbors = [
      [pos[0] + 1, pos[1]],
      [pos[0] - 1, pos[1]],
      [pos[0], pos[1] + 1],
      [pos[0], pos[1] - 1],
    ];
    for (let neighbor of neighbors) {
      let key = keyify(neighbor);
      if (!seen.has(key) && grid[neighbor[0]][neighbor[1]] !== "#") {
        queue.push({ pos: neighbor, cost: cost + 1 });
        seen.add(key);
      }
    }
  }
  throw new Error("oh god oh no");
}

function keyify(pos) {
  return pos.join(":");
}
