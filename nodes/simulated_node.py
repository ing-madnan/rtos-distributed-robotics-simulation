import time
import socket
import json

COORDINATOR = ("127.0.0.1", 5000)

def run_node(node_id):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(0.5)

    print(f"[{node_id}] mission-capable node started")

    while True:

        # -------------------------
        # SEND STATUS UPDATE
        # -------------------------
        status = {
            "type": "status",
            "node_id": node_id,
            "battery": 80
        }

        sock.sendto(json.dumps(status).encode(), COORDINATOR)

        # -------------------------
        # RECEIVE MISSION TASK
        # -------------------------
        try:
            data, _ = sock.recvfrom(1024)
            msg = json.loads(data.decode())

            if msg["type"] == "mission_task":
                step = msg["step"]
                mission = msg["mission"]

                print(f"[{node_id}] EXECUTING {step} of {mission}")

                # simulate work
                time.sleep(1.5)

        except socket.timeout:
            pass

        time.sleep(1)