import fs from "fs";
import path from "node:path";
import os from "node:os";
import {
  Worker,
  isMainThread,
  parentPort,
  workerData,
} from "node:worker_threads";

if (isMainThread) {
  console.time();


  const filename = "day25sample.txt";

  let lines = fs
    .readFileSync(path.join(import.meta.dirname, "inputs", filename), "utf-8")
    .split("\n");

  let graph = {};
  for (let line of lines) {
    let lr = line.split(": ");
    let l = lr[0];
    let r = lr[1].split(" ");
    if (!graph[l]) graph[l] = [];
    for (let comp of r) {
      if (!graph[comp]) graph[comp] = [];
      graph[l].push(comp);
      graph[comp].push(l);
    }
  }
  for (let key in graph) {
    graph[key].sort();
  }

  let keys = Object.keys(graph);
  let uniqueConnections = new Set();
  for (let key in graph) {
    for (let neighbor of graph[key]) {
      uniqueConnections.add([key, neighbor].toSorted().join(":"));
    }
  }
  let connections = [...uniqueConnections].map((conn) => conn.split(":"));

  let workers = [];
  let numCpus = os.cpus().length;
  console.log('num cpus:', numCpus);
  for (let i = 0; i < numCpus; i++) {
    const worker = new Worker(import.meta.filename);
    worker.on("message", (toCut) => {
      let sizes = new Set();
      for (let key of keys) {
        sizes.add(bfs(key, toCut, graph));
      }
      sizes = [...sizes];
      console.log(sizes[0] * sizes[1]);
      process.exit();
    });
    worker.on("error", (err) => {
      console.error("worker error:", err);
    });
    worker.on("exit", (code) => {
      if (code !== 0) {
        console.error("worker stopped with exit code", code);
      }
    });
    workers.push(worker);
  }

  let workerIdx = 0;
  for (let i = 0; i < connections.length - 2; i++) {
    for (let j = i + 1; j < connections.length - 1; j++) {
      for (let k = j + 1; k < connections.length; k++) {
        workers[workerIdx++].postMessage({
          firstKey: keys[0],
          keysLen: keys.length,
          toCut: {
            [connections[i][0]]: connections[i][1],
            [connections[j][0]]: connections[j][1],
            [connections[k][0]]: connections[k][1],
          },
          graph,
        });
        if (workerIdx === workers.length) workerIdx = 0;
      }
    }
  }
} else {
  // worker code
  parentPort.on("message", (message) => {
    let groupSize = bfs(message.firstKey, message.toCut, message.graph);
    if (groupSize !== message.keysLen) {
      parentPort.postMessage(message.toCut);
    }
  });
}

function bfs(start, toSkip, graph) {
  let queue = [start];
  let seen = new Set([start]);
  while (queue.length) {
    let curr = queue.pop();
    for (let connection of graph[curr]) {
      if (
        toSkip[curr] === connection ||
        toSkip[connection] === curr ||
        seen.has(connection)
      )
        continue;
      queue.push(connection);
      seen.add(connection);
    }
  }
  return seen.size;
}
