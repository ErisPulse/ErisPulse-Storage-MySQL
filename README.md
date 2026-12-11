[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-MySQL" />

# ErisPulse-Storage-MySQL

**MySQL / MariaDB storage for ErisPulse — async-native, fail-soft, drop-in via config.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

A storage driver for the [ErisPulse](https://github.com/ErisPulse/ErisPulse) framework, built on [aiomysql](https://github.com/aio-libs/aiomysql). Install it, point `storage.backend` at `mysql`, and `sdk.storage` speaks MySQL — the API is identical to SQLite, so business code never changes.

> Drivers are loaded by the framework through the registry. **Always use `sdk.storage`** — never import the backend class in business code.

## Install

```bash
pip install ErisPulse[mysql]
```

On framework 2.13+ the extra is a compatibility alias for this package; installing it directly works too:

```bash
pip install ErisPulse-Storage-MySQL
```

Requires `ErisPulse>=2.12.1,<3`, `aiomysql`, and `cryptography` (needed for MySQL 8's default `caching_sha2_password` auth). On framework 2.13+ the `ErisPulse[mysql]` extra pulls this package; on 2.12.x the extra installs the client dependencies directly.

## Enable

```toml
[ErisPulse.storage]
backend = "mysql"

[ErisPulse.storage.mysql]
host = "127.0.0.1"
port = 3306
user = "erispulse"
password = ""
database = "erispulse"
charset = "utf8mb4"
pool_min = 1
pool_max = 10
```

Config keys are unchanged from when MySQL was built in; omitted fields fall back to declared defaults. On startup the framework discovers and registers the `mysql` backend via the `erispulse.driver.storage` entry-point group — no code change needed.

## Use

```python
from ErisPulse import sdk

# With backend = "mysql", sdk.storage IS the MySQL backend.
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## Behavior

- Same interface as the SQLite / PostgreSQL drivers — switching backends is zero code change.
- Fail-soft: connection failure never blocks or crashes the framework. After pool retries are exhausted it enters a cooldown, storage operations fail fast, and it probes again when the cooldown ends.
- Connection parameter changes take effect on restart (a reminder is logged on config hot-reload).

## Migrating from built-in MySQL

Config stays the same — just install the package. The legacy import path `ErisPulse.Core.storage.mysql` remains as a compatibility shim during the transition (deprecated); it re-exports this package and is not the recommended way to consume storage.

Full reference: framework `docs/zh-CN/advanced/storage-backends.md`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-Postgres](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) · [Documentation](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-MySQL/issues)

</div>
