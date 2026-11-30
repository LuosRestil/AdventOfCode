import fs from "fs";
import path from "node:path";

console.time();

let filename1 = "day23.txt";
let filename2 = "day23_2.txt";

let grid = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename1), "utf-8")
  .split("\n")
  .map((row) => row.split(""));

let destinationCols = {
  3: "A",
  5: "B",
  7: "C",
  9: "D",
  A: 3,
  B: 5,
  C: 7,
  D: 9,
};
let restingCols = new Set([3, 5, 7, 9]);
let costs = {
  A: 1,
  B: 10,
  C: 100,
  D: 1000,
};

let cost = dijkstra({ state: JSON.stringify(grid), cost: 0 });
console.log(`Part 1: ${cost}`);

grid = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename2), "utf-8")
  .split("\n")
  .map((row) => row.split(""));

cost = dijkstra({ state: JSON.stringify(grid), cost: 0 });
console.log(`Part 2: ${cost}`);

console.timeEnd();

function dijkstra(initialState) {
  let openSet = [initialState];
  let closedSet = {};

  while (openSet.length) {
    let winnerIdx = 0;
    let winnerCost = Infinity;
    for (let i = 0; i < openSet.length; i++) {
      if (openSet[i].cost < winnerCost) {
        winnerCost = openSet[i].cost;
        winnerIdx = i;
      }
    }
    let curr = openSet.splice(winnerIdx, 1)[0];
    let state = JSON.parse(curr.state);
    if (isComplete(state)) {
      return curr.cost;
    }

    closedSet[curr.state] = true;
    let neighborStates = getNeighborStates(state, curr.cost);
    neighborStates = neighborStates.filter((ns) => !closedSet[ns.state]);

    for (let ns of neighborStates) {
      let existing = openSet.find((elem) => elem.state === ns.state);
      if (existing) {
        if (ns.cost < existing.cost) {
          existing.cost = ns.cost;
        }
      } else {
        openSet.push(ns);
      }
    }
  }
}

function isComplete(state) {
  for (let row = 2; row < state.length - 1; row++) {
    for (let col = 3; col <= 9; col += 2) {
      let char = state[row][col];
      if (destinationCols[col] !== char) return false;
    }
  }
  return true;
}

function getNeighborStates(state, cost) {
  let neighborStates = []; // {state: str, cost: int}
  // for each amphipod in the top row, try to move it home
  for (let col = 1; col <= 11; col++) {
    let char = state[1][col];
    if (char === ".") continue;
    let destRow = null;
    let destCol = destinationCols[char];
    let destColChars = [];
    for (let row = state.length - 2; row >= 2; row--) {
      destColChars.push(state[row][destCol]);
      if (state[row][destCol] === "." && !destRow) {
        destRow = row;
      }
    }
    if (destColChars.some((c) => c !== "." && c !== char)) continue;
    if (!destRow) continue;
    // move to destination row
    let start = Math.min(destCol, col) + 1;
    let end = Math.max(destCol, col);
    let intervening = state[1].slice(start, end);
    if (intervening.some((c) => c !== ".")) continue;

    let newState = JSON.parse(JSON.stringify(state));
    newState[destRow][destCol] = char;
    newState[1][col] = ".";
    let steps = destRow - 1;
    steps += Math.abs(col - destCol);
    neighborStates.push({
      state: JSON.stringify(newState),
      cost: cost + steps * costs[char],
    });
  }
  // then take the top amphipod of each column and stick it in one of the available slots
  for (let col = 3; col <= 9; col += 2) {
    let firstOccupiedRow = null;
    let char = null;
    for (let row = 2; row < state.length - 1; row++) {
      if (state[row][col] !== ".") {
        firstOccupiedRow = row;
        char = state[row][col];
        break;
      }
    }
    if (!firstOccupiedRow) continue;
    if (isHome(state, firstOccupiedRow, col)) continue;
    // left
    for (let i = col - 1; i >= 1; i--) {
      if (state[1][i] !== ".") break;
      if (restingCols.has(i)) continue;

      let newState = JSON.parse(JSON.stringify(state));
      newState[1][i] = char;
      newState[firstOccupiedRow][col] = ".";
      if (!winnable(newState)) continue;
      let steps = firstOccupiedRow - 1;
      steps += Math.abs(col - i);
      neighborStates.push({
        state: JSON.stringify(newState),
        cost: cost + steps * costs[char],
      });
    }
    // right
    for (let i = col + 1; i <= 11; i++) {
      if (state[1][i] !== ".") break;
      if (restingCols.has(i)) continue;

      let newState = JSON.parse(JSON.stringify(state));
      newState[1][i] = char;
      newState[firstOccupiedRow][col] = ".";
      if (!winnable(newState)) continue;
      let steps = firstOccupiedRow - 1;
      steps += Math.abs(col - i);
      neighborStates.push({
        state: JSON.stringify(newState),
        cost: cost + steps * costs[char],
      });
    }
  }
  return neighborStates;
}

function isHome(state, row, col) {
  for (let i = row; i < state.length - 1; i++) {
    if (state[i][col] !== destinationCols[col]) {
      return false;
    }
  }
  return true;
}

function winnable(state) {
  return true;

  let cols = [new Set(), new Set(), new Set(), new Set()];
  for (let row = 2; row < state.length - 1; row++) {
    for (let col = 3, i = 0; col <= 9; col += 2, i++) {
      let char = state[row][col];
      cols[i].add(char);
    }
  }
  let char = state[1][4];
  if (
    char !== "." &&
    (cols[0].has("B") ||
      cols[0].has("C") ||
      cols[0].has("D") ||
      cols[1].has("A") ||
      cols[2].has("A") ||
      cols[3].has("A"))
  ) {
    return false;
  }
  char = state[1][6];
  if (
    char !== "." &&
    (cols[0].has("C") ||
      cols[0].has("D") ||
      cols[1].has("C") ||
      cols[1].has("D") ||
      cols[2].has("A") ||
      cols[2].has("B") ||
      cols[3].has("A") ||
      cols[3].has("B"))
  ) {
    return false;
  }
  char = state[1][8];
  if (
    char !== "." &&
    (cols[0].has("D") ||
      cols[1].has("D") ||
      cols[2].has("D") ||
      cols[3].has("A") ||
      cols[3].has("B") ||
      cols[3].has("C"))
  ) {
    return false;
  }
  return true;
}
