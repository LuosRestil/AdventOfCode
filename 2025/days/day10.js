import fs from "fs";
import path from "node:path";

console.time();

let filename = "day10.txt";
let machines = fs
  .readFileSync(path.join(import.meta.dirname, "../inputs", filename), "utf-8")
  .split("\n")
  .map((row) => makeMachine(row));

let total = 0;
for (let machine of machines) {
  total += bfsLights(machine);
}
console.log(`Part 1: ${total}`);

total = 0;
for (let machine of machines) {
  console.log("processing joltage");
  total += bfsJoltage(machine);
}
console.log(`Part 2: ${total}`);

console.timeEnd();

function bfsLights(machine) {
  let startLights = Array(machine.lights.length).fill(".");
  let queue = [[startLights, 0]];
  let seen = new Set([startLights.join("")]);
  while (queue.length) {
    let curr = queue.shift();
    let lights = curr[0];
    let cost = curr[1];
    if (lights.join("") === machine.lights) {
      return cost;
    }
    for (let button of machine.buttons) {
      let neighbor = Array.from(lights);
      for (let num of button) {
        neighbor[num] = neighbor[num] == "#" ? "." : "#";
      }
      let neighborStr = neighbor.join("");
      if (!seen.has(neighborStr)) {
        queue.push([neighbor, cost + 1]);
        seen.add(neighborStr);
      }
    }
  }
  return null;
}

function bfsJoltage(machine) {
  let startJoltage = Array(machine.joltage.length).fill(0);
  let queue = [[startJoltage, 0]];
  let seen = new Set([startJoltage.join(",")]);
  while (queue.length) {
    let curr = queue.shift();
    let joltage = curr[0];
    let cost = curr[1];
    if (joltage.every((num, idx) => machine.joltage[idx] === num)) {
      return cost;
    }
    for (let button of machine.buttons) {
      let neighbor = Array.from(joltage);
      for (let num of button) {
        neighbor[num]++;
      }
      let neighborStr = neighbor.join(",");
      if (seen.has(neighborStr)) {
        continue;
      }
      seen.add(neighborStr);
      if (neighbor.some((num, idx) => num > machine.joltage[idx])) {
        continue;
      }
      queue.push([neighbor, cost + 1]);
    }
  }
  return null;
}

function makeMachine(row) {
  let components = row.split(" ");
  let lights = components[0].slice(1, components[0].length - 1);
  let buttons = components.slice(1, components.length - 1).map((button) =>
    button
      .slice(1, button.length - 1)
      .split(",")
      .map((num) => parseInt(num)),
  );
  let joltage = components
    .at(-1)
    .slice(1, components.at(-1).length - 1)
    .split(",")
    .map((num) => parseInt(num));
  return { lights, buttons, joltage };
}
