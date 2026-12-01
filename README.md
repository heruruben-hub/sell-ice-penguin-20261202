# Sell Ice to a Penguin in One Line

Entry for the make.fun bounty **"Sell Ice to a Penguin in One Line"**
(`u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624`).

## The pitch

> Sir, this isn't ordinary ice — it's a hand-chipped Antarctic vintage, aged ten thousand years and served on a silver tray: the only cube in the colony with a pedigree. Shall I put it on your tab?

195 characters, one line. The angle: a penguin already lives on ice, so the
only way to sell it more ice is to sell *status* — a hand-chipped vintage
glacier cube with a pedigree, served like fine dining. No snow, cold, or fish
jokes; the joke lands on luxury instead.

## How it works

`main.py` (Python 3 standard library only) writes the pitch to
`/output/entry.txt` — exactly one line, no trailing newline — and asserts the
gate before writing: 1–199 characters, single line, no leading/trailing
whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
