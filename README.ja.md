[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-MySQL" />

# ErisPulse-Storage-MySQL

**ErisPulse の MySQL / MariaDB ストレージドライバー——非同期ネイティブ、フェイルソフト、設定だけで切替可能。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) フレームワークのストレージドライバーです。[aiomysql](https://github.com/aio-libs/aiomysql) を基盤とします。インストール後に `storage.backend` を `mysql` に設定すると、`sdk.storage` が MySQL になります。インターフェースは SQLite と完全に同一のため、ビジネスコードの変更は不要です。

> ドライバーはフレームワークがレジストリ経由で読み込みます。**ビジネスコードでは必ず `sdk.storage` を使用してください**。バックエンドクラスを直接 import しないでください。

## インストール

```bash
pip install ErisPulse[mysql]
```

フレームワーク 2.13 以降では、この extras は本パッケージの互換エントリです。直接インストールしても等価です：

```bash
pip install ErisPulse-Storage-MySQL
```

`ErisPulse>=2.12.1,<3`、`aiomysql`、`cryptography` が必要です（MySQL 8 のデフォルト `caching_sha2_password` 認証に必須）。フレームワーク 2.13 以降の `ErisPulse[mysql]` は本パッケージを取得します。2.12.x ではこの extras がクライアント依存を直接インストールします。

## 有効化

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

設定値は組み込み時代と完全に同一で、未指定の項目は宣言済みのデフォルト値になります。起動時にフレームワークが entry-points グループ `erispulse.driver.storage` 経由で `mysql` バックエンドを自動検出・登録するため、他のコード変更は不要です。

## 使い方

```python
from ErisPulse import sdk

# backend = "mysql" のとき、sdk.storage は MySQL バックエンドです。
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## 動作

- インターフェースは SQLite / PostgreSQL ドライバーと完全に同一で、バックエンド切替にコード変更は不要です。
- フェイルソフト：接続失敗はフレームワークをブロックせず、クラッシュさせません。プール再試行を使い切るとクールダウンに入り、その間のストレージ操作は即時失敗し、クールダウン終了後に自動で再接続を試みます。
- 接続パラメータの変更は再起動で反映されます（設定ホットリロード時に再起動リマインダーのログを出力）。

## 組み込み MySQL からの移行

設定はそのままで、本パッケージを追加インストールするだけです。旧 import パス `ErisPulse.Core.storage.mysql` は移行期の互換シム（非推奨）として残り、本パッケージを re-export します。推奨されるストレージの利用方法ではありません。

詳細はフレームワークドキュメント `docs/zh-CN/advanced/storage-backends.md` を参照してください。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-Postgres](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) · [ドキュメント](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-MySQL/issues)

</div>
