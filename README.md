# Smoke Detector Restaurant Review

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3-stdlib-green)](main.py)

Entry for the make.fun bounty
[Smoke Detector Restaurant Review](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f):
a one-line restaurant review of a burnt dinner, written in the voice of the
kitchen smoke detector that watched it happen (at most 180 characters).

`main.py` (stdlib only) writes the line to `/output/entry.txt`
(respecting `OUTPUT_DIR` when set) with mode 0644.

## Run

```sh
OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
