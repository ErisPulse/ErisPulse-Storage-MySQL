[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-MySQL" />

# ErisPulse-Storage-MySQL

**ErisPulse 的 MySQL / MariaDB 儲存驅動——非同步原生、故障軟降級、改設定即用。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) 框架的儲存驅動，基於 [aiomysql](https://github.com/aio-libs/aiomysql)。安裝後把 `storage.backend` 指向 `mysql`，`sdk.storage` 即為 MySQL——介面與 SQLite 完全一致，業務程式碼零改動。

> 驅動由框架經註冊表載入。**業務程式碼一律使用 `sdk.storage`**，不要直接 import 後端類別。

## 安裝

```bash
pip install ErisPulse[mysql]
```

框架 2.13+ 的 extras 是本套件的相容入口，直接安裝等價：

```bash
pip install ErisPulse-Storage-MySQL
```

依賴 `ErisPulse>=2.12.1,<3`、`aiomysql`、`cryptography`（MySQL 8 預設 `caching_sha2_password` 認證必需）。框架 2.13+ 的 `ErisPulse[mysql]` 會拉取本套件；2.12.x 下該 extras 直接安裝用戶端依賴。

## 啟用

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

設定取值與內建時期完全一致，未寫的項目取宣告預設值。啟動時框架經 entry-points 組 `erispulse.driver.storage` 自動發現並註冊 `mysql` 後端，無需其它程式碼改動。

## 使用

```python
from ErisPulse import sdk

# backend = "mysql" 時，sdk.storage 即 MySQL 後端。
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## 行為

- 介面與 SQLite / PostgreSQL 驅動完全一致，切換後端零程式碼改動。
- 故障軟降級：連線失敗不阻塞、不崩潰框架。建池重試耗盡後進入冷卻期，期間儲存操作快速失敗，冷卻結束自動重連試探。
- 連線參數變更需重啟生效（設定熱更新時輸出重啟提醒日誌）。

## 從內建 MySQL 遷移

設定不變，補裝本套件即可。舊匯入路徑 `ErisPulse.Core.storage.mysql` 在過渡期保留為相容墊片（已棄用），re-export 本套件，不是推薦的儲存消費方式。

完整說明見框架文件 `docs/zh-CN/advanced/storage-backends.md`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-Postgres](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) · [文件](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-MySQL/issues)

</div>
