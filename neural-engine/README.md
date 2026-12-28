# neural-engine

Runs the public ink net that won the First Letters prize on PHerc 0211 on the Neural Engine of a Mac (Apple Silicon, macOS 15 or later).

1. `pip install torch coremltools`, then `python winner_on_mac.py get weights.safetensors` (893 MB, from the author's own release).
2. `python winner_on_mac.py build weights.safetensors stack.npy net.mlpackage` (`stack.npy`: 16 layers of a surface volume, uint8).
3. `python winner_on_mac.py compare weights.safetensors stack.npy net.mlpackage` prints speed and largest difference on your data.
4. `python winner_on_mac.py run stack.npy net.mlpackage map.npy` writes the whole ink map (OME-Zarr and folders of .tif work too).
5. Without the download: `python winner_on_mac.py tiny out` does all of it with a small random net.

| 93 windows of 128 px from the public scans of six scrolls | result |
|---|---|
| largest difference of a chance (0 to 1) from the ordinary run | .0034; middle window .0009 |
| lowest agreement of a window, r | .99989 |
| windows without an answer | 0 |
| Neural Engine, Apple M5 Pro | .17 s a window; .35 s in a short run of 3 windows |
| PyTorch, one thread of the same busy Mac | 7 to 17 s a window |

Six of the 93 windows also set the 16 bit scales. The first start of a new net takes about 20 s to 2 minutes and some disk space.
**Weak sides:** 16 bit numbers. Core ML can also run the net on the processor (`--units cpu`), but less exactly: on the small random net
chances were off by up to .021 there, by .007 on the Neural Engine. The programs use the engine.
A window whose numbers grow too large gets no answer instead of a wrong one. We timed one Mac that had other work to do; PyTorch had one
thread only, and we did not compare with its graphics chip, which may well be as fast. Building and comparing takes up to about 4 GB of memory. The net itself is not ours,
and it is not better here than elsewhere.

**How it is built,** if you port a net yourself: the 16 layers lie side by side as channels, every norm is scaled first so that its numbers fit into
16 bit, and SiLU is written out as x / (1 + e^-x) instead of using the built-in one.

Net and weights: priyankaranke, [release studio-softloss-20261023](https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt/releases/tag/studio-softloss-20261023).
The code of that repository is MIT. Check its page for the licence of the weights before you use them for anything but research.
