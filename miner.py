from hashlib import sha256
import time

MAX_NONCE = 100000000000

def SHA256(text):
    return sha256(text.encode("ascii")).hexdigest()

def mine(block_number, transactions, previous_hash, prefix_zeros, progress_callback=None, update_interval=1000):
    prefix_str = '0'*prefix_zeros
    start = time.time()
    for nonce in range(MAX_NONCE):
        text = str(block_number) + transactions + previous_hash + str(nonce)
        new_hash = SHA256(text)
        if nonce % update_interval == 0 and progress_callback is not None:
            # send progress update: (nonce, elapsed_time, latest_hash)
            progress_callback(nonce, time.time() - start, new_hash)
        if new_hash.startswith(prefix_str):
            elapsed = time.time() - start
            return {
                "success": True,
                "nonce": nonce,
                "hash": new_hash,
                "time": elapsed
            }
    return {
        "success": False,
        "error": f"Couldn't find correct hash after trying {MAX_NONCE} times"
    }