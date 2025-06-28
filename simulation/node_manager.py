import multiprocessing
import os
from nodes.simulated_node import run_node


def start_node(node_id):
    print(f"[STARTING] {node_id} PID={os.getpid()}")
    run_node(node_id)


def run_simulation():
    node_ids = ["node_1", "node_2", "node_3"]

    processes = []

    for node_id in node_ids:
        p = multiprocessing.Process(target=start_node, args=(node_id,))
        p.start()
        processes.append(p)

    print("[SIMULATION] all nodes started")

    for p in processes:
        p.join()


if __name__ == "__main__":
    run_simulation()