# blind-check

Mixes squares of your ink map with bare papyrus, turned backs and known letters, and counts what judges say without knowing which is which.

1. List your squares in a table: kind, sheet, square, file, y, x (`python blind_check.py --help` explains the kinds).
2. `python blind_check.py deal squares.tsv pile` makes numbered sheets and an empty answer file for each of three judges.
3. Give each judge only their own folder. Never show them `key.json`.
4. `python blind_check.py count pile` prints the table and two chances: front against its own back, and front against bare papyrus.
5. Try it without any data: `python examples/blind_example.py out` (made-up strokes, toy judges).

Too few known letters marked, or too many dark squares? Then it says so and gives no result.
**It can't tell you** that something is ink, only that judges tell your squares from bare papyrus. You must supply the turned backs: read
the same surface with the order of its layers reversed. Squares of one sheet are counted together; sheets are taken as independent.
