# It Works on My Machine: One Line Excuse

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the make.fun bounty
`u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`.

`main.py` (stdlib only, Python 3.13) writes one line — the excuse
right after "it works on my machine": the real API key lived in a
`.env` that was never committed, so the demo died at 9 a.m. in front
of the client — to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`), with no trailing newline. The write
is atomic and the file is left readable (mode 0644).

## Run it

```sh
python3 main.py
```

## The line

> It works on my machine — the .env with the real API key was never committed, and the demo died at 9 a.m. in front of the client.

License: MIT.
