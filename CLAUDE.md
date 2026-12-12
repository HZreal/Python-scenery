# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

Personal Python learning notes, not an application. Scripts are meant to be read and run one file at a time (`python path/to/note.py`). There is no package install, no test runner config, and no CI. New notes should match the surrounding style: a short header comment (often in Chinese) plus a runnable example, not a library API.

## Run

```bash
pip install -r requirements.txt   # optional; Gitpod init does this
python language/grammar/1.1_grammar.py
```

`requirements.txt` only pins a subset of third-party libs. Many notes import packages that are not listed. Do not treat a missing import as a bug; ask before adding a dependency.

There is no project-wide lint or pytest suite. The only real unit tests live under `algorithms/ported/algorithms_test/` (stdlib `unittest`, imports assume that directory is on `sys.path` — run them from the test file's directory). Files named `test_*.py` elsewhere are exercises, not a suite.

## Layout

| Path | Contents |
|---|---|
| `language/` | grammar, magic methods, closures/decorators, stdlib, regex, logging, CLI |
| `concurrency/` | threads, processes, asyncio, gevent |
| `web/` | sockets, a hand-rolled static server and mini framework, WSGI, Tornado, gRPC, etcd |
| `libraries/` | third-party snippets, GUI, MinIO, small projects |
| `patterns/` | one pattern per file |
| `algorithms/classic/` | sort, kmp/rk, dynamic programming, recursion |
| `algorithms/leetcode/` | own solutions and leetbook notes |
| `algorithms/ported/` | vendored Java-to-Python port — keep the attribution in its README, do not restyle it |
| `middleware/` | MySQL, Redis, ES, Neo4j, RabbitMQ, Kafka — expect a local service; hosts are placeholders |
| `security/` | openssl notes and `generate.sh` (do not commit generated keys) |
| `notes/` | markdown notes |

## Conventions

- Keep a new example in the topic folder that already covers that idea. Prefer one self-contained `.py` over extracting shared helpers.
- Comments are often Chinese. Match the file you are editing.
- Do not add private keys, certificates, or real hostnames. `.gitignore` already ignores `*.pem`, `*.key`, `*.crt`.
- Middleware, GUI, gRPC, and web-server scripts bind ports or talk to external services. Do not start them unless asked.
- `.gitpod.yml` only runs `pip install -r requirements.txt`.
