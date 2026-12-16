export function getAllPermutations(list) {
  if (list.length === 1) {
    return [list];
  }

  let perms = [];
  for (let i = 0; i < list.length; i++) {
    let curr = list[i];
    let remaining = getAllPermutations(
      list.slice(0, i).concat(list.slice(i + 1, list.length)),
    );
    for (let perm of remaining) {
      perms.push([curr, ...perm]);
    }
  }

  return perms;
}

export function getHashKey(...args) {
  return args.join(":");
}

export function getNextIdx(arr, idx) {
  idx++;
  if (idx === arr.length) idx = 0;
  return idx;
}

export function getPrevIdx(arr, idx) {
  idx--;
  if (idx < 0) idx = arr.length - 1;
  return idx;
}

export function find2D(grid, char) {
  for (let i = 0; i < grid.length; i++) {
    for (let j = 0; j < grid[0].length; j++) {
      if (grid[i][j] === char) return [i, j];
    }
  }
  return null;
}

export function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

export function pointsAreEqual(a, b) {
  return a[0] === b[0] && a[1] === b[1];
}

export function getNeighbors(pos, dist = 1) {
  return [
    [pos[0] - dist, pos[1]],
    [pos[0] + dist, pos[1]],
    [pos[0], pos[1] - dist],
    [pos[0], pos[1] + dist],
  ];
}

export function isOnGrid(grid, pos) {
  return isInGrid(grid, pos);
}

export function isInGrid(grid, pos) {
  return (
    pos[0] >= 0 &&
    pos[0] < grid.length &&
    pos[1] >= 0 &&
    pos[1] < grid[0].length
  );
}

export function gridGetPos(grid, pos) {
  return grid[pos[0]][pos[1]];
}

export function gridSetPos(grid, pos, val) {
  grid[pos[0]][pos[1]] = val;
}

export function printGrid(grid) {
  for (let i = 0; i < grid.length; i++) {
    for (let j = 0; j < grid[0].length; j++) {
      process.stdout.write(grid[i][j]);
    }
    process.stdout.write("\n");
  }
}

export function getManhattanDistance(a, b) {
  return Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]);
}

export function getAllNeighborsAtManhattanDistance(pos, dist) {
  const neighbors = [];
  for (
    let row = pos[0] - dist, offset = 0;
    row <= pos[0] + dist;
    row++, offset = dist - Math.abs(pos[0] - row)
  ) {
    for (let col = pos[1] - offset; col <= pos[1] + offset; col++) {
      if (row === 0 && col === 0) continue;
      neighbors.push([row, col]);
    }
  }
  return neighbors;
}
export class Vec2 {
  constructor(x, y) {
    this.x = x;
    this.y = y;
  }

  add(other) {
    this.x += other.x;
    this.y += other.y;
    return this;
  }

  sub(other) {
    this.x -= other.x;
    this.y -= other.y;
    return this;
  }

  scale(scalar) {
    this.x *= scalar;
    this.y *= scalar;
    return this;
  }

  mag() {
    return Math.sqrt(this.x * this.x + this.y * this.y);
  }

  normalize() {
    this.scale(1 / this.mag());
    return this;
  }

  setMag(mag) {
    this.normalize().scale(mag);
    return this;
  }

  copy() {
    return new Vec2(this.x, this.y);
  }

  rotateDegrees(degrees) {
    let rad = Vec2.degToRad(degrees);
    let newX = this.x * Math.cos(rad) - this.y * Math.sin(rad);
    let newY = this.x * Math.sin(rad) + this.y * Math.cos(rad);
    this.x = newX;
    this.y = newY;
    return this;
  }

  static degToRad(degrees) {
    return degrees * (Math.PI / 180);
  }
}

export function arrEq(arr1, arr2) {
  if (arr1.length !== arr2.length) return false;
  for (let i = 0; i < arr1.length; i++) {
    if (arr1[i] !== arr2[i]) {
      return false;
    }
  }
  return true;
}

export function gcd(a, b) {
  while (b > 0) {
    [a, b] = [b, a % b];
  }
  return a;
}

export function lcm(a, b) {
  return (a * b) / gcd(a, b);
}

/**
 * A* grid search with manhattan distance heuristic
 * Does not currently include "from"
 * @param {{x: number, y: number, cost: number}} start
 * @param {{x: number, y: number}} end
 * @param {{Set}} allowList
 * @returns {number} lowest cost
 */
export function aStarGrid(start, end, grid, allowList) {
  let openSet = [start];
  let closedSet = {};

  while (openSet.length) {
    let winnerIdx = 0;
    let winnerF = Infinity;
    for (let i = 0; i < openSet.length; i++) {
      let heuristic =
        Math.abs(openSet[i].x - end.x) + Math.abs(openSet[i].y - end.y);
      let f = openSet[i].cost + heuristic;
      if (f < winnerF) {
        winnerF = f;
        winnerIdx = i;
      }
    }
    let curr = openSet.splice(winnerIdx, 1)[0];

    if (curr.x === end.x && curr.y === end.y) {
      return curr.cost;
    }

    if (!closedSet[curr.y]) closedSet[curr.y] = {};
    if (!closedSet[curr.y][curr.x]) closedSet[curr.y][curr.x] = {};
    closedSet[curr.y][curr.x] = true;

    let neighbors = [
      // move
      { y: curr.y - 1, x: curr.x, cost: curr.cost + 1 },
      { y: curr.y + 1, x: curr.x, cost: curr.cost + 1 },
      { y: curr.y, x: curr.x - 1, cost: curr.cost + 1 },
      { y: curr.y, x: curr.x + 1, cost: curr.cost + 1 },
    ];
    neighbors = neighbors.filter((neighbor) => {
      if (closedSet[neighbor.y]?.[neighbor.x]) return false;
      if (neighbor.y < 0 || neighbor.x < 0) return false;
      return allowList.has(grid[neighbor.y]?.[neighbor.x]);
    });

    for (let neighbor of neighbors) {
      let existing = openSet.find(
        (elem) => elem.y === neighbor.y && elem.x === neighbor.x,
      );
      if (existing) {
        if (neighbor.cost < existing.cost) {
          existing.cost = neighbor.cost;
        }
      } else {
        openSet.push(neighbor);
      }
    }
  }
}

/**
 * @param {any[][]} grid
 * @param {Function} callback - f(x, y)
 */
export function gridIter(grid, callback) {
  for (let y = 0; y < grid.length; y++) {
    for (let x = 0; x < grid[0].length; x++) {
      callback(x, y);
    }
  }
}

export function mod(num, m) {
  let res = num % m;
  if (res < 0n) res += m;
  return res;
}

/**
 * @param {num[]} start [row, col]
 * @param {num[]} end [row, col]
 * @param {T[][]} grid 
 * @param {Set<T>} blockers 
 */
export function bfs(start, end, grid, blockers) {
  const queue = [{ pos: start, cost: 0, from: null }];
  const seen = Array(grid.length).fill(null).map(()=>Array(grid[0].length).fill(false));
  while (queue.length) {
    const curr = queue.shift();
    const pos = curr.pos;
    const cost = curr.cost;
    if (arrEq(pos, end)) {
      return curr;
    }
    let neighbors = getNeighbors(pos);
    for (let neighbor of neighbors) {
      if (
        isOnGrid(grid, neighbor) &&
        !seen[neighbor[0]][neighbor[1]] &&
        !blockers.has(grid[neighbor[0]][neighbor[1]])
      ) {
        queue.push({ pos: neighbor, cost: cost + 1, from: curr });
        seen[neighbor[0]][neighbor[1]] = true;
      }
    }
  }
  return null;
}
