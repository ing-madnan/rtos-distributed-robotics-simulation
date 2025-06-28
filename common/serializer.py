import json

def serialize(message: dict) -> bytes:
    return json.dumps(message).encode("utf-8")


def deserialize(message_bytes: bytes) -> dict:
    try:
        return json.loads(message_bytes.decode("utf-8"))
    except Exception as e:
        print(f"[SERIALIZER ERROR] {e}")
        return {}