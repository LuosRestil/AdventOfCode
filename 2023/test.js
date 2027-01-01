import os from "node:os";
import {
  Worker,
  isMainThread,
  parentPort,
  workerData,
} from "node:worker_threads";

if (isMainThread) {
  const numCpus = os.cpus().length;
  console.log("num cpus:", numCpus);
  for (let i = 0; i < numCpus; i++) {
    let exits = 0;
    const worker = new Worker(import.meta.filename);
    worker.on("message", (res) => {
      console.log("received result:", res);
      worker.terminate();
    });
    worker.on("error", (err) => {
      console.error("worker error:", err);
    });
    worker.on("exit", (code) => {
      if (code !== 0) {
        console.error("worker stopped with exit code", code);
      }
    });
    worker.postMessage([i * 1, i * 2, i * 3, i * 4, i * 5]);
  }
  console.log("workers created");
} else {
  parentPort.on("message", (data) => {
    const res = data.reduce((acc, curr) => acc + curr, 0);
    parentPort.postMessage(res);
    process.exit(0);
  });
}
