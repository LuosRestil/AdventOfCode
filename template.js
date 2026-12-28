import fs from "fs";
import path from "node:path";

console.time();

const filename = "day00.txt";

const lines = fs
  .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
  .split("\n");

console.timeEnd();