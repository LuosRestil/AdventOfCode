import fs from "fs";
import path from "node:path";

function main() {
  let scanners = fs
    .readFileSync(
      path.join(import.meta.dirname, "inputs", "day19.txt"),
      "utf-8",
    )
    .split("\n\n")
    .map((chunk) => new Scanner(chunk));
  scanners[0].pos = { x: 0, y: 0, z: 0 };

  let lastNulls = scanners.filter((scanner) => scanner.pos === null).length;
  while (scanners.some((scanner) => scanner.pos === null)) {
    for (let i = 0; i < scanners.length; i++) {
      for (let j = 0; j < scanners.length; j++) {
        let a = scanners[i];
        let b = scanners[j];
        if (a === b || a.pos === null || b.pos !== null) {
          continue;
        }
        let matched = compare(a, b);
        if (matched) {
          console.log(`${i} matched with ${j}`);
        }
      }
    }
    const nulls = scanners.filter((scanner) => scanner.pos === null).length;
    console.log(`${nulls} remain null`);
    if (nulls === lastNulls) {
      break;
    }
    lastNulls = nulls;
  }

  if (lastNulls !== 0) {
    throw new Error(`failure, ${lastNulls} scanner positions unfound`);
  }

  const beacons = new Set();
  for (let scanner of scanners) {
    if (scanner.pos !== null) {
      for (let beacon of scanner.beacons) {
        beacons.add(pointToKey(addPoints(beacon, scanner.pos)));
      }
    }
  }
  console.log(`Part 1: ${beacons.size}`);

  let maxManhattan = 0;
  for (let a of scanners) {
    for (let b of scanners) {
      const dist = manhattanDist(a.pos!, b.pos!);
      if (dist > maxManhattan) {
        maxManhattan = dist;
      }
    }
  }
  console.log(`Part 2: ${maxManhattan}`);
}

type Point = {
  x: number;
  y: number;
  z: number;
};

class Scanner {
  pos: Point | null;
  beacons: Point[];
  beaconRotations: Point[][];
  constructor(textChunk: string) {
    this.pos = null;
    this.beacons = textChunk.split("\n").slice(1).map((row) => {
      let split = row.split(",");
      return {
        x: parseInt(split[0]),
        y: parseInt(split[1]),
        z: parseInt(split[2]),
      };
    });
    this.beaconRotations = this.getBeaconRotations();
  }

  getBeaconRotations() {
    const beaconRotations: Point[][] = Array(24)
      .fill(null)
      .map(() => []);
    for (let beacon of this.beacons) {
      beaconRotations[0].push({ x: beacon.x, y: beacon.y, z: beacon.z });
      beaconRotations[1].push({ x: beacon.y, y: -beacon.x, z: beacon.z });
      beaconRotations[2].push({ x: -beacon.x, y: -beacon.y, z: beacon.z });
      beaconRotations[3].push({ x: -beacon.y, y: beacon.x, z: beacon.z });

      beaconRotations[4].push({ x: beacon.x, y: -beacon.z, z: beacon.y });
      beaconRotations[5].push({ x: -beacon.z, y: -beacon.x, z: beacon.y });
      beaconRotations[6].push({ x: -beacon.x, y: beacon.z, z: beacon.y });
      beaconRotations[7].push({ x: beacon.z, y: beacon.x, z: beacon.y });

      beaconRotations[8].push({ x: beacon.x, y: -beacon.y, z: -beacon.z });
      beaconRotations[9].push({
        x: -beacon.y,
        y: -beacon.x,
        z: -beacon.z,
      });
      beaconRotations[10].push({
        x: -beacon.x,
        y: beacon.y,
        z: -beacon.z,
      });
      beaconRotations[11].push({ x: beacon.y, y: beacon.x, z: -beacon.z });

      beaconRotations[12].push({ x: beacon.x, y: beacon.z, z: -beacon.y });
      beaconRotations[13].push({
        x: beacon.z,
        y: -beacon.x,
        z: -beacon.y,
      });
      beaconRotations[14].push({
        x: -beacon.x,
        y: -beacon.z,
        z: -beacon.y,
      });
      beaconRotations[15].push({
        x: -beacon.z,
        y: beacon.x,
        z: -beacon.y,
      });

      beaconRotations[16].push({ x: beacon.y, y: beacon.z, z: beacon.x });
      beaconRotations[17].push({ x: beacon.z, y: -beacon.y, z: beacon.x });
      beaconRotations[18].push({
        x: -beacon.y,
        y: -beacon.z,
        z: beacon.x,
      });
      beaconRotations[19].push({ x: -beacon.z, y: beacon.y, z: beacon.x });

      beaconRotations[20].push({
        x: beacon.y,
        y: -beacon.z,
        z: -beacon.x,
      });
      beaconRotations[21].push({
        x: -beacon.z,
        y: -beacon.y,
        z: -beacon.x,
      });
      beaconRotations[22].push({
        x: -beacon.y,
        y: beacon.z,
        z: -beacon.x,
      });
      beaconRotations[23].push({ x: beacon.z, y: beacon.y, z: -beacon.x });
    }
    return beaconRotations;
  }
}

/**
 * a must already have a known position, and its
 * beacons must be set to the global rotation
 */
function compare(a: Scanner, b: Scanner): boolean {
  if (a === b) return false;
  const bRots = b.beaconRotations;
  for (let rot of bRots) {
    let matches = matchBeacons(a.beacons, rot, a, b);
    if (matches) {
      return true;
    }
  }
  return false;
}

function matchBeacons(
  aBeacons: Point[],
  bBeacons: Point[],
  a: Scanner,
  b: Scanner,
): boolean {
  for (let aBeacon of aBeacons) {
    let aNorm = normalizeTo(aBeacons, aBeacon);
    let aNormSet = new Set(aNorm.map((point) => pointToKey(point)));
    for (let bBeacon of bBeacons) {
      let bNorm = normalizeTo(bBeacons, bBeacon);
      let common = aNormSet.intersection(
        new Set(bNorm.map((point) => pointToKey(point))),
      );
      if (common.size >= 12) {
        let ref = keyToPoint(common.values().next().value!);
        let refGlobal = addPoints(ref, aBeacon, a.pos!);
        let bRelative = addPoints(ref, bBeacon);
        b.pos = subPoints(refGlobal, bRelative);
        b.beacons = bBeacons;
        return true;
      }
    }
  }
  return false;
}

function normalizeTo(beacons: Point[], base: Point): Point[] {
  let normalized = [];
  for (let beacon of beacons) {
    normalized.push(subPoints(beacon, base));
  }
  return normalized;
}

function pointToKey(point: Point): string {
  return `${point.x}:${point.y}:${point.z}`;
}

function keyToPoint(key: string): Point {
  let split = key.split(":");
  return {
    x: parseInt(split[0]),
    y: parseInt(split[1]),
    z: parseInt(split[2]),
  };
}

function addPoints(...points: Point[]): Point {
  let ans = { x: 0, y: 0, z: 0 };
  for (let point of points) {
    ans.x += point.x;
    ans.y += point.y;
    ans.z += point.z;
  }
  return ans;
}

function subPoints(a: Point, b: Point): Point {
  return { x: a.x - b.x, y: a.y - b.y, z: a.z - b.z };
}

function manhattanDist(a: Point, b: Point): number {
  return Math.abs(a.x - b.x) + Math.abs(a.y - b.y) + Math.abs(a.z - b.z);
}

console.time();
main();
console.timeEnd();
