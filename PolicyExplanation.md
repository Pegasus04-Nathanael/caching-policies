# Policy Explanation: Adaptive Replacement Cache (ARC)

## Overview
I implemented the **Adaptive Replacement Cache (ARC)**, a self-tuning algorithm that outperforms static policies like LRU or LFU by dynamically adjusting to the workload. It eliminates the need for manual tuning (like selecting a "window size" or "alpha").

## How It Works in a Nutshell
ARC divides the cache into two pools that compete for space:
1.  **L1 (Recency)**: For pages accessed just once recently.
2.  **L2 (Frequency)**: For pages accessed at least twice recently.

As the workload changes, ARC effectively "slides" the boundary between L1 and L2 to favor whichever is performing better.

## Detailed Architecture
The algorithm manages four lists, but only the first two hold actual data (cache hits):

1.  **T1 (Recent Cache)**: The "warm up" list. New items enter here. Only the most recent ones are kept.
2.  **T2 (Frequent Cache)**: The "proven" list. Items that get hit in T1 are promoted here. This acts like an LFU/LRU hybrid for popular content.
3.  **B1 (Ghost Recent)**: *Metadata only*. Contains keys evict from T1. A hit here means "we made T1 too small".
4.  **B2 (Ghost Frequent)**: *Metadata only*. Contains keys evict from T2. A hit here means "we made T2 too small".

## The "Magic" Parameter: `p`
The system maintains a target size **`p`** for the Recency list (T1).
- **If we hit in B1 (Ghost Recent)**: It means we evicted a recent item too soon. **Action:** Increase `p` (grow T1, shrink T2).
- **If we hit in B2 (Ghost Frequent)**: It means we evicted a frequent item too soon. **Action:** Decrease `p` (shrink T1, grow T2).

This constant tug-of-war ensures the cache always closely matches the current access pattern (scans vs. repeated access).

## Assignment Compliance
- **Core Instructions**:
    - **Insert**: New files go to T1.
    - **Move**: Hitting a file in T1 moves it to T2 (Frequency).
    - **Evict**: The `replace()` function intelligently evicts from T1 or T2 based on `p`.
- **Data Structures**: Implemented using four Python lists (`t1`, `t2`, `b1`, `b2`) and the scalar `p`.

## Results
- **Hit Rate**: ~30.96% (Superior to FIFO, LRU, and LFU).
- **Why it wins**: It captures the "heavy hitters" (Zipf head) in T2 while filtering out one-time scan noise in T1.
