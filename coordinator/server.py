from network.udp_socket import UDPSocket
import time
import json

server = UDPSocket(host="127.0.0.1", port=5000)

nodes = {}
current_step_index = 0

MISSION = {
    "id": "mission_alpha",
    "steps": [
        "scan_area",
        "collect_data",
        "process_data",
        "return_base"
    ]
}

print("[COORDINATOR] Mission controller active")

# -------------------------
# SELECT BEST NODE
# -------------------------
def best_node():
    active_nodes = list(nodes.keys())
    if not active_nodes:
        return None
    return active_nodes[0]  # simple policy (can upgrade later)

# -------------------------
# SEND TASK
# -------------------------
def send_task(node_id, task):
    cmd = {
        "type": "mission_task",
        "mission": MISSION["id"],
        "step": task,
        "timestamp": time.time()
    }

    addr = nodes[node_id]["addr"]
    server.send(json.dumps(cmd).encode(), addr)

    print(f"[MISSION] {task} → {node_id}")

# -------------------------
# ADVANCE MISSION
# -------------------------
def advance_mission():
    global current_step_index

    if current_step_index >= len(MISSION["steps"]):
        print("[MISSION COMPLETE]")
        return

    node_id = best_node()

    if node_id:
        task = MISSION["steps"][current_step_index]
        send_task(node_id, task)
        current_step_index += 1

while True:
    data, addr = server.receive()
    msg = json.loads(data.decode())

    node_id = msg.get("node_id")

    # register node
    if node_id not in nodes:
        nodes[node_id] = {
            "addr": addr,
            "last_seen": time.time(),
            "status": "ACTIVE"
        }
        print(f"[NEW NODE] {node_id}")

    nodes[node_id]["last_seen"] = time.time()

    # log
    print(f"[RECV] {msg['type']} from {node_id}")

    # -------------------------
    # CHECK IF READY FOR NEXT STEP
    # -------------------------
    if msg["type"] == "status":
        advance_mission()