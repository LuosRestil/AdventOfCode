import fs from "fs";

let scanners = fs
  .readFileSync("inputs/day19sample.txt", "utf-8")
  .split("\n\n")
  .map((chunk) => new Scanner(chunk));
scanners[0].pos = { x: 0, y: 0, z: 0 };

type Point = {
  x: number;
  y: number;
  z: number;
};

class Scanner {
  pos: Point | null;
  beacons: Point[]
  constructor(textChunk: string) {
    this.pos = null;
    this.beacons = textChunk.split('\n').map(row => {
      let split = row.split(',');
      return {
        x: parseInt(split[0]),
        y: parseInt(split[1]),
        z: parseInt(split[2])
      }
    });
  }
}
