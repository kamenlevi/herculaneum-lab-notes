# label-shift

Moves an ink label that was drawn on a finer scan up and left, onto the ink of the 9 µm scan.

1. Bring the label to the size of the coarse surface volume. One px of the label is then one px of the scan.
2. By the rule: `python label_shift.py label.png moved.png --label-um 2.399 --scan-um 9.362`
3. By the measured table: `python label_shift.py label.png moved.png --label-um 2.399 --scroll 0139` (`--table` prints it).
4. If you shrank the label with cv2 or PIL, add `--shrunk 4` (your factor).
5. Use `moved_known.png` as well: the strip at the edge is "not known", not "no ink".

| scroll | scan | label drawn on | rule | measured, down / right |
|---|---|---|---|---|
| PHerc 0139 | 9.362 µm | 1.129 µm | 8.79 px | 9.3 / 8.7 px |
| PHerc 0139 | 9.362 | 2.399 | 7.44 | 7.8 / 7.4 |
| PHerc 0814 | 9.362 | 1.129 | 8.79 | 9.4 / 8.3 (reckoned, not measured) |
| PHerc 0814 | 9.362 | 2.399 | 7.44 | 8.0 / 7.1 |
| PHerc 0500P2 | 9.362 | 2.215 | 7.63 | 7.6 / 7.8 |
| PHerc 0343P | 8.64 | 2.215 | 7.44 | 7.0 / 7.0 |

The rule and its cause were published first by evilaliv3: [villa issue 2243](https://github.com/ScrollPrize/villa/issues/2243). The table is ours.
**Weak sides:** only on PHerc 0139 were pictures of both scans compared; elsewhere the numbers come from the public meshes and the match of the
scans. Within one piece of 0139 the shift varies by about 1.7 px in rows and 1.4 px in columns. **Move a label only once,** and check first
that the file you have was not mended already.
