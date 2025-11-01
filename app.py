import streamlit as st
import threading
import time
import matplotlib.pyplot as plt
from miner import mine, SHA256

st.set_page_config(page_title="SHA-256 Miner Demo", layout="centered")

st.title("💎 Simple SHA-256 Miner (Proof-of-Work Demo)")
st.write("Interactive demo: enter block data and difficulty, then click **Start Mining**.")

block_number = st.number_input("Block number", min_value=1, value=5)
transactions = st.text_area("Transactions (comma-separated)", "Kharwal->Aman->20, Amazon->Google->45")
previous_hash = st.text_input("Previous hash", "0000000xa036944e29568d0cff17edbe038f81208fecf9a66be9a2b8321c6ec7")
difficulty = st.slider("Difficulty (leading zeros)", 1, 7, 4)
update_interval = st.number_input("Progress update interval (nonces)", min_value=100, value=1000, step=100)

progress_text = st.empty()
chart_area = st.empty()
result_area = st.empty()

def interactive_mine():
    prefix_str = '0' * difficulty
    start_time = time.time()
    hashes_tried = []
    times = []

    for nonce in range(100000000000):
        text = str(block_number) + transactions + previous_hash + str(nonce)
        new_hash = SHA256(text)
        if nonce % update_interval == 0:
            elapsed = time.time() - start_time
            progress_text.write(f"⛏️ Nonce tried: {nonce} | Elapsed: {elapsed:.2f}s | Hash: {new_hash[:20]}...")
            hashes_tried.append(nonce)
            times.append(elapsed)

            # Update live chart
            fig, ax = plt.subplots()
            ax.plot(times, hashes_tried, label="Nonces Tried", linewidth=2)
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Nonces Tried")
            ax.set_title("Mining Progress Over Time")
            ax.legend()
            chart_area.pyplot(fig)
            plt.close(fig)

        if new_hash.startswith(prefix_str):
            total_time = time.time() - start_time
            result_area.success(
                f"✅ Successfully mined with nonce: {nonce}\n"
                f"Time: {total_time:.2f} seconds\n"
                f"Hash: {new_hash}"
            )
            return

    result_area.error("❌ Couldn't find correct hash after trying all nonces.")

if st.button("🚀 Start Mining"):
    st.warning("Mining started — please wait. Difficulty affects speed.")
    thread = threading.Thread(target=interactive_mine)
    thread.start()
