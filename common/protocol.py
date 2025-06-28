import time

def create_message(node_id, msg_type):
    return {
        "node_id": node_id,
        "type": msg_type,
        "timestamp": time.time()
    }