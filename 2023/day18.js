import fs from "fs";
import path from "node:path";

console.time();

const filename = "day18.txt";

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
const pts = [];
for (let line of input) {
  let dist = parseInt(line.slice(line.length - 7, line.length - 2), 16);
  let dirIdx = parseInt(line.at(-2));
  let dir = dirs[dirIdx];
  let next = { x: curr.x + dir.x * dist, y: curr.y + dir.y * dist };
  segments.push({ from: curr, to: next, outer: true, dirIdx });
  pts.push(curr);
  curr = next;
}

let vertSegs = segments
  .filter((seg) => seg.dirIdx === 1 || seg.dirIdx === 3)
  .toSorted((a, b) => a.from.x - b.from.x);
let horizSegs = segments
  .filter((seg) => seg.dirIdx === 0 || seg.dirIdx === 2)
  .toSorted((a, b) => a.from.y - b.from.y);

for (let i = 0; i < segments.length; i++) {
  const segment = segments[i];
  if (!segment.outer) continue;
  const nextSegment = segments[(i + 1) % segments.length];
  let dirDiff = nextSegment.dirIdx - segment.dirIdx;
  if (dirDiff === 1 || dirDiff === -3) continue;

  if (segment.dirIdx === 0) {
    for (let j = 0; j < vertSegs.length; j++) {
      let other = vertSegs[j];
      if (
        other.from.x > segment.to.x &&
        isBetween(segment.to.y, other.from.y, other.to.y)
      ) {
        let newSeg = {
          from: segment.to,
          to: { x: other.from.x, y: segment.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        };
        segments.push(newSeg);
        horizSegs.push(newSeg);
        horizSegs.sort((a, b) => a.from.y - b.from.y);
        pts.push(newSeg.to);
        break;
      }
    }
  } else if (segment.dirIdx === 2) {
    for (let j = vertSegs.length - 1; j >= 0; j--) {
      let other = vertSegs[j];
      if (
        other.from.x < segment.to.x &&
        isBetween(segment.to.y, other.from.y, other.to.y)
      ) {
        let newSeg = {
          from: segment.to,
          to: { x: other.from.x, y: segment.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        };
        segments.push(newSeg);
        horizSegs.push(newSeg);
        horizSegs.sort((a, b) => a.from.y - b.from.y);
        pts.push(newSeg.to);
        break;
      }
    }
  } else if (segment.dirIdx === 1) {
    for (let j = 0; j < horizSegs.length; j++) {
      let other = horizSegs[j];
      if (
        other.from.y > segment.to.y &&
        isBetween(segment.to.x, other.from.x, other.to.x)
      ) {
        let newSeg = {
          from: segment.to,
          to: { x: segment.to.x, y: other.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        };
        segments.push(newSeg);
        vertSegs.push(newSeg);
        vertSegs.sort((a, b) => a.from.x - b.from.x);
        pts.push(newSeg.to);
        break;
      }
    }
  } else if (segment.dirIdx === 3) {
    for (let j = horizSegs.length - 1; j >= 0; j--) {
      let other = horizSegs[j];
      if (
        other.from.y < segment.to.y &&
        isBetween(segment.to.x, other.from.x, other.to.x)
      ) {
        let newSeg = {
          from: segment.to,
          to: { x: segment.to.x, y: other.to.y },
          outer: false,
          dirIdx: segment.dirIdx,
        };
        segments.push(newSeg);
        vertSegs.push(newSeg);
        vertSegs.sort((a, b) => a.from.x - b.from.x);
        pts.push(newSeg.to);
        break;
      }
    }
  }
}

// find rects
let rects = new Set();
for (let seg of segments.filter((seg) => seg.outer)) {
  let rectFound = false;
  let corner = seg.to;
  let sharedXes = pts.filter((pt) => pt.x === corner.x && pt.y !== corner.y);
  let sharedYs = pts.filter((pt) => pt.y === corner.y && pt.x !== corner.x);
  for (let sharedX of sharedXes) {
    for (let sharedY of sharedYs) {
      let oppositeCorner = pts.find(
        (pt) => pt.x === sharedY.x && pt.y === sharedX.y,
      );
      if (oppositeCorner) {
        let x1 = Math.min(corner.x, oppositeCorner.x);
        let y1 = Math.min(corner.y, oppositeCorner.y);
        let x2 = Math.max(corner.x, oppositeCorner.x);
        let y2 = Math.max(corner.y, oppositeCorner.y);

        if (validRect(x1, y1, x2, y2)) {
          rects.add(`${x1}:${y1}:${x2}:${y2}`);
          if (rectFound) {
            console.log("multiple rects found");
          }
          rectFound = true;
        }
      }
    }
  }
  if (!rectFound) {
    console.log("no rect found");
  }
}

let total = 0;
rects.forEach((rect) => {
  let [x1, y1, x2, y2] = rect.split(":").map((num) => parseInt(num));
  let width = x2 - x1 - 1;
  let height = y2 - y1 - 1;
  total += width * height;
});
segments.forEach(
  (seg) =>
    (total +=
      Math.abs(seg.from.x - seg.to.x) + Math.abs(seg.from.y - seg.to.y)),
);
total -= segments.filter(seg => !seg.outer).length;
console.log(total);
// 60955414918831 too low

function isBetween(x, a, b) {
  let min = Math.min(a, b);
  let max = min === a ? b : a;
  return x >= min && x <= max;
}

function validRect(x1, y1, x2, y2) {
  let count = 0;

  let curr = { x: x1, y: y1 };
  let dest = { x: x1, y: y2 };
  // console.log('curr:', curr, 'dest:', dest);
  let currSeg = vertSegs.find((seg) => isOnVertSeg(seg, curr));
  if (!currSeg) return false;
  let ptsOnLine = pts
    .filter((pt) => pt.x === curr.x && pt.y > curr.y)
    .toSorted((a, b) => a.y - b.y);
  let ptIdx = 0;
  while (!ptsEq(curr, dest)) {
    count++;
    if (count > 100) {
      console.log("infinite loop top-left down");
      return false;
    }
    // get next point down
    let next = ptsOnLine[ptIdx];
    if (isOnVertSeg(currSeg, next)) {
      curr = next;
      ptIdx++;
    } else {
      // connect segs
      let nextSeg = vertSegs.find(
        (seg) =>
          (ptsEq(curr, seg.from) || ptsEq(curr, seg.to)) && seg !== currSeg,
      );
      if (!nextSeg) return false;
      currSeg = nextSeg;
    }
  }
  // console.log('pass gate 1');

  curr = { x: x2, y: y1 };
  dest = { x: x2, y: y2 };
  currSeg = vertSegs.find((seg) => isOnVertSeg(seg, curr));
  if (!currSeg) return false;
  ptsOnLine = pts
    .filter((pt) => pt.x === curr.x && pt.y > curr.y)
    .toSorted((a, b) => a.y - b.y);
  ptIdx = 0;
  while (!ptsEq(curr, dest)) {
    count++;
    if (count > 100) {
      console.log("infinite loop top-right down");
      return false;
    }
    let next = ptsOnLine[ptIdx];
    if (isOnVertSeg(currSeg, next)) {
      curr = next;
      ptIdx++;
    } else {
      let nextSeg = vertSegs.find(
        (seg) =>
          (ptsEq(curr, seg.from) || ptsEq(curr, seg.to)) && seg !== currSeg,
      );
      if (!nextSeg) return false;
      currSeg = nextSeg;
    }
  }
  // console.log('pass gate 2');

  curr = { x: x1, y: y1 };
  dest = { x: x2, y: y1 };
  currSeg = horizSegs.find((seg) => isOnHorizSeg(seg, curr));
  if (!currSeg) return false;
  ptsOnLine = pts
    .filter((pt) => pt.y === curr.y && pt.x > curr.x)
    .toSorted((a, b) => a.x - b.x);
  ptIdx = 0;
  while (!ptsEq(curr, dest)) {
    count++;
    if (count > 100) {
      console.log("infinite loop top-left right");
      return false;
    }
    let next = ptsOnLine[ptIdx];
    if (isOnHorizSeg(currSeg, next)) {
      curr = next;
      ptIdx++;
    } else {
      let nextSeg = horizSegs.find(
        (seg) =>
          (ptsEq(curr, seg.from) || ptsEq(curr, seg.to)) && seg !== currSeg,
      );
      if (!nextSeg) return false;
      currSeg = nextSeg;
    }
  }
  // console.log('pass gate 3');

  curr = { x: x1, y: y2 };
  dest = { x: x2, y: y2 };
  currSeg = horizSegs.find((seg) => isOnHorizSeg(seg, curr));
  // console.log('curr, dest, currSeg');
  // console.log(curr, dest, currSeg);
  if (!currSeg) {
    // console.log('no curr seg');
    return false;
  }
  ptsOnLine = pts
    .filter((pt) => pt.y === curr.y && pt.x > curr.x)
    .toSorted((a, b) => a.x - b.x);
  // console.log(ptsOnLine);
  ptIdx = 0;
  while (!ptsEq(curr, dest)) {
    count++;
    if (count > 100) {
      console.log("infinite loop bottom-left right");
      return false;
    }
    let next = ptsOnLine[ptIdx];
    if (isOnHorizSeg(currSeg, next)) {
      curr = next;
      ptIdx++;
    } else {
      let nextSeg = horizSegs.find(
        (seg) =>
          (ptsEq(curr, seg.from) || ptsEq(curr, seg.to)) && seg !== currSeg,
      );
      if (!nextSeg) {
        return false;
      }
      currSeg = nextSeg;
    }
  }
  // console.log('pass gate 4');

  return true;
}

function ptsEq(a, b) {
  return a.x === b.x && a.y === b.y;
}

function isOnVertSeg(seg, pt) {
  return pt.x === seg.from.x && isBetween(pt.y, seg.from.y, seg.to.y);
}

function isOnHorizSeg(seg, pt) {
  return pt.y === seg.from.y && isBetween(pt.x, seg.from.x, seg.to.x);
}
