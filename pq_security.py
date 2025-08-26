import base64, zlib, json, time, os, hashlib

LOG_FILE = "logs/pq_log.json"

def gen_keypair(algorithm="Kyber"):
    return {
        "public_key": f"{algorithm}::pub_{hashlib.sha256(str(time.time()).encode()).hexdigest()[:8]}",
        "private_key": f"{algorithm}::priv_{hashlib.sha256(str(time.time()).encode()).hexdigest()[:8]}"
    }

def z5_compress(data: str) -> str:
    compressed = zlib.compress(data.encode("utf-8"))
    return "Z5::" + base64.b64encode(compressed).decode("utf-8")

def z5_decompress(data: str) -> str:
    if not data.startswith("Z5::"):
        raise ValueError("Invalid Z5 format")
    compressed = base64.b64decode(data[4:].encode("utf-8"))
    return zlib.decompress(compressed).decode("utf-8")

def sign_message(message: str, private_key: str) -> str:
    signature = z5_compress(f"{private_key}:{message}")
    log_event("sign", message, signature)
    return signature

def verify_signature(message: str, signature: str, public_key: str) -> bool:
    try:
        decompressed = z5_decompress(signature)
        return message in decompressed
    except Exception:
        return False

def log_event(action, message, result):
    entry = {
        "action": action,
        "message": message,
        "result": result,
        "timestamp": time.time()
    }
    entries = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            try:
                entries = json.load(f)
            except:
                entries = []
    entries.append(entry)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)
