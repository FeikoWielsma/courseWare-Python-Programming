# Archive

The generated `*-Marp.pdf` and `*-Marp.html` files are optional static versions
of the two slide decks. The main course folders contain the current Slidev
presentations and PDFs. The Marp HTML files open directly from disk.

Rebuild these fallbacks with `bun run --cwd build build -- --marp` and
`bun run --cwd build build -- libraries --marp`. Both commands write to this
folder.
