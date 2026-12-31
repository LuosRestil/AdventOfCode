import fs from "fs";
import path from "node:path";

console.time();

const filename = "day18.txt";

const input = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n");

let dirs = [
  { x: 1, y: 0 }, // right
  { x: 0, y: 1 }, // down
  { x: -1, y: 0 }, // left
  { x: 0, y: -1 }, // up
];
let curr = { x: 0, y: 0 };
let segments = [];
let pts = [];
for (let line of input) {
  let dist = parseInt(line.slice(line.length - 7, line.length - 2), 16);
  let dirIdx = parseInt(line.at(-2));

  // pt 1
  // dist = parseInt(line.split(" ")[1]);
  // dirIdx = ["R", "D", "L", "U"].indexOf(line[0]);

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

createHorizontalSegments();
createVerticalSegments();

makeSegsUnique();
makePtsUnique();

// find rects
let rects = [];
for (let topLeft of pts) {
  let vertSeg = vertSegs.filter(
    (seg) =>
      seg.from.x === topLeft.x &&
      isBetween(topLeft.y, seg.from.y, seg.to.y) &&
      (seg.from.y > topLeft.y || seg.to.y > topLeft.y),
  )[0];
  let horizSeg = horizSegs.filter(
    (seg) =>
      seg.from.y === topLeft.y &&
      isBetween(topLeft.x, seg.from.x, seg.to.x) &&
      (seg.from.x > topLeft.x || seg.to.x > topLeft.x),
  )[0];
  if (!vertSeg || !horizSeg) continue;
  let topRightPts = pts
    .filter((pt) => pt.y === horizSeg.from.y && pt.x > topLeft.x)
    .toSorted((a, b) => a.x - b.x);
  if (!topRightPts.length) continue;
  let bottomLeftPts = pts
    .filter((pt) => pt.x === vertSeg.from.x && pt.y > topLeft.y)
    .toSorted((a, b) => a.y - b.y);
  if (!bottomLeftPts.length) continue;
  let topRight = topRightPts[0];
  let bottomLeft = bottomLeftPts[0];
  let bottomRight = pts.find(
    (pt) => pt.x === topRight.x && pt.y === bottomLeft.y,
  );
  if (!bottomRight) continue;
  let vertSeg2 = vertSegs.filter(
    (seg) =>
      seg.from.x === topRight.x &&
      isBetween(topRight.y, seg.from.y, seg.to.y) &&
      isBetween(bottomRight.y, seg.from.y, seg.to.y),
  );
  if (!vertSeg2.length) continue;
  let horizSeg2 = horizSegs.filter(
    (seg) =>
      seg.from.y === bottomRight.y &&
      isBetween(bottomLeft.x, seg.from.x, seg.to.x) &&
      isBetween(bottomRight.x, seg.from.x, seg.to.x),
  );
  if (!horizSeg2.length) continue;
  rects.push({
    x1: topLeft.x,
    y1: topLeft.y,
    x2: bottomRight.x,
    y2: bottomRight.y,
  });
}

let fill = 0;
for (let rect of rects) {
  let area = (rect.x2 - rect.x1 + 1) * (rect.y2 - rect.y1 + 1);
  let perimeterTopBottom = rect.x2 - rect.x1 + 1;
  let perimeterSides = rect.y2 - rect.y1 + 1 - 2;
  let perimeter = perimeterTopBottom * 2 + perimeterSides * 2;
  fill += area - perimeter;
}

let perimeters = 0;
for (let seg of segments) {
  let len =
    Math.abs(seg.from.x - seg.to.x) + Math.abs(seg.from.y - seg.to.y) + 1;
  perimeters += len;
}

let ptUses = 0;
for (let pt of pts) {
  let vert = vertSegs.filter(
    (seg) => pt.x === seg.from.x && isBetween(pt.y, seg.from.y, seg.to.y),
  );
  let horiz = horizSegs.filter(
    (seg) => pt.y === seg.from.y && isBetween(pt.x, seg.from.x, seg.to.x),
  );
  ptUses += vert.length + horiz.length;
}

console.log("ans:", fill + perimeters - ptUses + pts.length);

console.timeEnd();

function createHorizontalSegments() {
  let segs = segments.filter((seg) => seg.outer);
  for (let i = 0; i < segs.length; i++) {
    const seg = segs[i];
    const nextSeg = segs[(i + 1) % segs.length];
    let dirDiff = nextSeg.dirIdx - seg.dirIdx;
    if (dirDiff === 1 || dirDiff === -3) continue;

    if (seg.dirIdx === 0) {
      for (let j = 0; j < vertSegs.length; j++) {
        let other = vertSegs[j];
        if (
          other.from.x > seg.to.x &&
          isBetween(seg.to.y, other.from.y, other.to.y)
        ) {
          let minX = Math.min(seg.to.x, other.from.x);
          let maxX = minX === seg.to.x ? other.from.x : seg.to.x;
          let newSeg = {
            from: { x: minX, y: seg.to.y },
            to: { x: maxX, y: seg.to.y },
            outer: false,
          };
          segments.push(newSeg);
          horizSegs.push(newSeg);
          pts.push(newSeg.to);
          break;
        }
      }
    } else if (seg.dirIdx === 2) {
      for (let j = vertSegs.length - 1; j >= 0; j--) {
        let other = vertSegs[j];
        if (
          other.from.x < seg.to.x &&
          isBetween(seg.to.y, other.from.y, other.to.y)
        ) {
          let minX = Math.min(seg.to.x, other.from.x);
          let maxX = minX === seg.to.x ? other.from.x : seg.to.x;
          let newSeg = {
            from: { x: minX, y: seg.to.y },
            to: { x: maxX, y: seg.to.y },
            outer: false,
          };
          segments.push(newSeg);
          horizSegs.push(newSeg);
          pts.push(newSeg.from);
          break;
        }
      }
    }
  }

  segs = segments.filter((seg) => seg.outer);
  for (let i = segs.length - 1; i >= 0; i--) {
    const seg = segs[i];
    let prevSegIdx = i - 1;
    if (prevSegIdx === -1) prevSegIdx = segs.length - 1;
    const prevSeg = segs[prevSegIdx];
    let dirDiff = prevSeg.dirIdx - seg.dirIdx;
    if (dirDiff !== 1) continue;

    if (seg.dirIdx === 2) {
      for (let j = 0; j < vertSegs.length; j++) {
        let other = vertSegs[j];
        if (
          other.from.x > seg.from.x &&
          isBetween(seg.from.y, other.from.y, other.to.y)
        ) {
          let minX = Math.min(seg.from.x, other.from.x);
          let maxX = minX === seg.from.x ? other.from.x : seg.from.x;
          let newSeg = {
            from: { x: minX, y: seg.to.y },
            to: { x: maxX, y: seg.to.y },
            outer: false,
          };
          pts.push(newSeg.to);
          if (other.outer) {
            segments.push(newSeg);
            horizSegs.push(newSeg);
            break;
          }
        }
      }
    } else if (seg.dirIdx === 0) {
      for (let j = vertSegs.length - 1; j >= 0; j--) {
        let other = vertSegs[j];
        if (
          other.from.x < seg.from.x &&
          isBetween(seg.from.y, other.from.y, other.to.y)
        ) {
          let minX = Math.min(seg.from.x, other.from.x);
          let maxX = minX === seg.from.x ? other.from.x : seg.from.x;
          let newSeg = {
            from: { x: minX, y: seg.to.y },
            to: { x: maxX, y: seg.to.y },
            outer: false,
          };
          pts.push(newSeg.from);
          if (other.outer) {
            segments.push(newSeg);
            horizSegs.push(newSeg);
            break;
          }
        }
      }
    }
  }

  horizSegs.sort((a, b) => a.from.y - b.from.y);
}

function createVerticalSegments() {
  let segs = segments.filter((seg) => seg.outer);
  for (let i = 0; i < segs.length; i++) {
    const seg = segs[i];
    const nextSeg = segs[(i + 1) % segs.length];
    let dirDiff = nextSeg.dirIdx - seg.dirIdx;
    if (dirDiff === 1 || dirDiff === -3) continue;

    if (seg.dirIdx === 1) {
      for (let j = 0; j < horizSegs.length; j++) {
        let other = horizSegs[j];
        if (
          other.from.y > seg.to.y &&
          isBetween(seg.to.x, other.from.x, other.to.x)
        ) {
          let minY = Math.min(seg.to.y, other.from.y);
          let maxY = minY === seg.to.y ? other.from.y : seg.to.y;
          let newSeg = {
            from: { x: seg.to.x, y: minY },
            to: { x: seg.to.x, y: maxY },
            outer: false,
          };
          pts.push(newSeg.to);
          if (other.outer) {
            segments.push(newSeg);
            vertSegs.push(newSeg);
            break;
          }
        }
      }
    } else if (seg.dirIdx === 3) {
      for (let j = horizSegs.length - 1; j >= 0; j--) {
        let other = horizSegs[j];
        if (
          other.from.y < seg.to.y &&
          isBetween(seg.to.x, other.from.x, other.to.x)
        ) {
          let minY = Math.min(seg.to.y, other.from.y);
          let maxY = minY === seg.to.y ? other.from.y : seg.to.y;
          let newSeg = {
            from: { x: seg.to.x, y: minY },
            to: { x: seg.to.x, y: maxY },
            outer: false,
          };
          pts.push(newSeg.from);
          if (other.outer) {
            segments.push(newSeg);
            vertSegs.push(newSeg);
            break;
          }
        }
      }
    }
  }

  segs = segments.filter((seg) => seg.outer);
  for (let i = segs.length - 1; i >= 0; i--) {
    const seg = segs[i];
    let prevSegIdx = i - 1;
    if (prevSegIdx === -1) prevSegIdx = segs.length - 1;
    const prevSeg = segs[prevSegIdx];
    let dirDiff = prevSeg.dirIdx - seg.dirIdx;
    if (dirDiff !== 1 && dirDiff !== -3) continue;

    if (seg.dirIdx === 3) {
      for (let j = 0; j < horizSegs.length; j++) {
        let other = horizSegs[j];
        if (
          other.from.y > seg.from.y &&
          isBetween(seg.from.x, other.from.x, other.to.x)
        ) {
          let minY = Math.min(seg.from.y, other.from.y);
          let maxY = minY === seg.from.y ? other.from.y : seg.from.y;
          let newSeg = {
            from: { x: seg.to.x, y: minY },
            to: { x: seg.to.x, y: maxY },
            outer: false,
          };
          pts.push(newSeg.to);
          if (other.outer) {
            segments.push(newSeg);
            vertSegs.push(newSeg);
            break;
          }
        }
      }
    } else if (seg.dirIdx === 1) {
      for (let j = horizSegs.length - 1; j >= 0; j--) {
        let other = horizSegs[j];
        if (
          other.from.y < seg.from.y &&
          isBetween(seg.from.x, other.from.x, other.to.x)
        ) {
          let minY = Math.min(seg.from.y, other.from.y);
          let maxY = minY === seg.from.y ? other.from.y : seg.from.y;
          let newSeg = {
            from: { x: seg.to.x, y: minY },
            to: { x: seg.to.x, y: maxY },
            outer: false,
          };
          pts.push(newSeg.from);
          if (other.outer) {
            segments.push(newSeg);
            vertSegs.push(newSeg);
            break;
          }
        }
      }
    }
  }
}

function isBetween(x, a, b) {
  let min = Math.min(a, b);
  let max = min === a ? b : a;
  return x >= min && x <= max;
}

function keyifyPt(pt) {
  return `${pt.x}:${pt.y}`;
}

function unkeyifyPt(pt) {
  let splitPt = pt.split(":");
  return { x: parseInt(splitPt[0]), y: parseInt(splitPt[1]) };
}

function keyifySeg(seg) {
  return `${seg.from.x}:${seg.from.y}:${seg.to.x}:${seg.to.y}:${seg.outer ? 1 : 0}`;
}

function unkeyifySeg(seg) {
  let splitSeg = seg.split(":");
  return {
    from: { x: parseInt(splitSeg[0]), y: parseInt(splitSeg[1]) },
    to: { x: parseInt(splitSeg[2]), y: parseInt(splitSeg[3]) },
    outer: parseInt(splitSeg[4]) === 1 ? true : false,
  };
}

function makeSegsUnique() {
  segments = [...new Set(segments.map((seg) => keyifySeg(seg)))].map((seg) =>
    unkeyifySeg(seg),
  );
  vertSegs = [...new Set(vertSegs.map((seg) => keyifySeg(seg)))].map((seg) =>
    unkeyifySeg(seg),
  );
  horizSegs = [...new Set(horizSegs.map((seg) => keyifySeg(seg)))].map((seg) =>
    unkeyifySeg(seg),
  );
}

function makePtsUnique() {
  pts = [...new Set(pts.map((pt) => keyifyPt(pt)))]
    .map((pt) => unkeyifyPt(pt))
    .toSorted((a, b) => (a.x === b.x ? a.y - b.y : a.x - b.x));
}
