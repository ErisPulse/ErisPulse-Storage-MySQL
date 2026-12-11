[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-MySQL" />

# ErisPulse-Storage-MySQL

**ErisPulse 的 MySQL / MariaDB 存储驱动——异步原生、故障软降级、改配置即用。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) 框架的存储驱动，基于 [aiomysql](https://github.com/aio-libs/aiomysql)。装包后把 `storage.backend` 指向 `mysql`，`sdk.storage` 即为 MySQL——接口与 SQLite 完全一致，业务代码零改动。

> 驱动由框架经注册表加载。**业务代码一律使用 `sdk.storage`**，不要直接 import 后端类。

## 安装

```bash
pip install ErisPulse[mysql]
```

框架 2.13+ 的 extras 是本包的兼容入口，直接装包等价：

```bash
pip install ErisPulse-Storage-MySQL
```

依赖 `ErisPulse>=2.12.1,<3`、`aiomysql`、`cryptography`（MySQL 8 默认 `caching_sha2_password` 认证必需）。框架 2.13+ 的 `ErisPulse[mysql]` 会拉取本包；2.12.x 下该 extras 直接安装客户端依赖。

## 启用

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

配置取值与内置时期完全一致，没写的项取声明默认值。启动时框架经 entry-points 组 `erispulse.driver.storage` 自动发现并注册 `mysql` 后端，无需其它代码改动。

## 使用

```python
from ErisPulse import sdk

# backend = "mysql" 时，sdk.storage 即 MySQL 后端。
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## 行为

- 接口与 SQLite / PostgreSQL 驱动完全一致，切换后端零代码改动。
- 故障软降级：连接失败不阻塞、不崩溃框架。建池重试耗尽后进入冷却期，期间存储操作快速失败，冷却结束自动重连试探。
- 连接参数变更需重启生效（配置热更新时输出重启提醒日志）。

## 从内置 MySQL 迁移

配置不变，补装本包即可。旧导入路径 `ErisPulse.Core.storage.mysql` 在过渡期保留为兼容垫片（已弃用），re-export 本包，不是推荐的存储消费方式。

完整说明见框架文档 `docs/zh-CN/advanced/storage-backends.md`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-Postgres](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) · [文档](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-MySQL/issues)

</div>
