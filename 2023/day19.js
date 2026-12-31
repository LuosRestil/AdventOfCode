import fs from "fs";
import path from "node:path";

console.time();

const filename = "day19.txt";

const input = fs.readFileSync(
  path.join(import.meta.dirname, "inputs", filename),
  "utf-8",
);
const chunks = input.split("\n\n");
let partsChunk = chunks[1].split("\n");
let instructionsChunk = chunks[0].split("\n");

let parts = parseParts(partsChunk);
let instructions = parseInstructions(instructionsChunk);

let total = 0;
for (let part of parts) {
  let instruction = "in";
  while (instruction !== "A" && instruction !== "R") {
    instruction = evaluate(part, instructions[instruction]);
  }
  if (instruction === "A") {
    total += Object.values(part).reduce((acc, curr) => acc + curr);
  }
}
console.log(`Part 1: ${total}`);
let passingRanges = getPassingRanges(
  {
    x: { min: 1, max: 4000 },
    m: { min: 1, max: 4000 },
    a: { min: 1, max: 4000 },
    s: { min: 1, max: 4000 },
  },
  "in",
  0,
);
console.log(
  `Part 2: ${passingRanges
    .map((range) => countPossibilities(range))
    .reduce((acc, curr) => acc + curr)}`,
);

console.timeEnd();

function parseParts(partsChunk) {
  let parts = [];
  for (let line of partsChunk) {
    const [x, m, a, s] = line.match(/(\d+)/g).map((num) => parseInt(num));
    parts.push({ x, m, a, s });
  }
  return parts;
}

function parseInstructions(instructionsChunk) {
  let instructions = {};
  for (let line of instructionsChunk) {
    const splitLine = line.split("{");
    const key = splitLine[0];
    const instructionsString = splitLine[1].slice(0, splitLine[1].length - 1);
    const instructionsList = instructionsString
      .split(",")
      .map((instructionString) => {
        if (instructionString.includes(":")) {
          let instruction = {};
          let halves = instructionString.split(":");
          instruction.destination = halves[1];
          let parts;
          if (halves[0].includes(">")) {
            instruction.compType = "gt";
            parts = halves[0].split(">");
          } else if (halves[0].includes("<")) {
            instruction.compType = "lt";
            parts = halves[0].split("<");
          } else {
            throw new Error("mistaken parsing assumption");
          }
          instruction.component = parts[0];
          instruction.compVal = parseInt(parts[1]);
          return instruction;
        } else {
          return { destination: instructionString };
        }
      });
    instructions[key] = instructionsList;
  }
  return instructions;
}

function evaluate(part, instructions) {
  for (let instruction of instructions) {
    if (instruction.compType === "gt") {
      if (part[instruction.component] > instruction.compVal) {
        return instruction.destination;
      }
    } else if (instruction.compType === "lt") {
      if (part[instruction.component] < instruction.compVal) {
        return instruction.destination;
      }
    } else {
      return instruction.destination;
    }
  }
}

function getPassingRanges(ranges, key, i) {
  if (key === "A") {
    return [ranges];
  } else if (key === "R") {
    return [];
  }
  if (i === instructions[key].length) return [];

  let instruction = instructions[key][i];
  if (instruction.compType === "gt") {
    let newRanges1 = copyRanges(ranges);
    let newRanges2 = copyRanges(ranges);
    newRanges1[instruction.component].min = instruction.compVal + 1;
    newRanges2[instruction.component].max = instruction.compVal;
    return getPassingRanges(newRanges1, instruction.destination, 0).concat(
      getPassingRanges(newRanges2, key, i + 1),
    );
  } else if (instruction.compType === "lt") {
    let newRanges1 = copyRanges(ranges);
    let newRanges2 = copyRanges(ranges);
    newRanges1[instruction.component].max = instruction.compVal - 1;
    newRanges2[instruction.component].min = instruction.compVal;
    return getPassingRanges(newRanges1, instruction.destination, 0).concat(
      getPassingRanges(newRanges2, key, i + 1),
    );
  } else {
    return getPassingRanges(ranges, instruction.destination, 0);
  }
}

function copyRanges(ranges) {
  return {
    x: { min: ranges.x.min, max: ranges.x.max },
    m: { min: ranges.m.min, max: ranges.m.max },
    a: { min: ranges.a.min, max: ranges.a.max },
    s: { min: ranges.s.min, max: ranges.s.max },
  };
}

function countPossibilities(range) {
  return (
    (range.x.max - range.x.min + 1) *
    (range.m.max - range.m.min + 1) *
    (range.a.max - range.a.min + 1) *
    (range.s.max - range.s.min + 1)
  );
}
