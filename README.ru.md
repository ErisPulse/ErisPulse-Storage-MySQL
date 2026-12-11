[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-Storage-MySQL" />

# ErisPulse-Storage-MySQL

**Хранилище MySQL / MariaDB для ErisPulse — асинхронное, отказоустойчивое, переключается настройкой.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Драйвер хранилища для фреймворка [ErisPulse](https://github.com/ErisPulse/ErisPulse), построенный на [aiomysql](https://github.com/aio-libs/aiomysql). Установите пакет, укажите `storage.backend = "mysql"` — и `sdk.storage` работает с MySQL. Интерфейс идентичен SQLite, поэтому бизнес-код не меняется.

> Драйверы загружаются фреймворком через реестр. **Всегда используйте `sdk.storage`** — не импортируйте класс бэкенда в бизнес-коде.

## Установка

```bash
pip install ErisPulse[mysql]
```

В фреймворке 2.13+ этот extras — совместимый вход в данный пакет; прямая установка эквивалентна:

```bash
pip install ErisPulse-Storage-MySQL
```

Требуется `ErisPulse>=2.12.1,<3`, `aiomysql` и `cryptography` (необходим для аутентификации `caching_sha2_password`, используемой MySQL 8 по умолчанию). В фреймворке 2.13+ extras `ErisPulse[mysql]` подтягивает этот пакет; в 2.12.x тот же extras устанавливает клиентские зависимости напрямую.

## Включение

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

Значения настроек полностью совпадают с периодом встроенной реализации; неуказанные поля берут объявленные значения по умолчанию. При запуске фреймворк автоматически обнаруживает и регистрирует бэкенд `mysql` через группу entry-points `erispulse.driver.storage` — другие изменения кода не нужны.

## Использование

```python
from ErisPulse import sdk

# При backend = "mysql" sdk.storage — это бэкенд MySQL.
await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## Поведение

- Интерфейс идентичен драйверам SQLite / PostgreSQL — переключение бэкенда не требует изменений кода.
- Отказоустойчивость: сбой подключения не блокирует и не роняет фреймворк. После исчерпания повторов создания пула включается период охлаждения, в течение которого операции хранилища быстро завершаются неудачей, а по его окончании выполняется автоматическая повторная попытка подключения.
- Изменения параметров подключения вступают в силу после перезапуска (при горячей перезагрузке конфигурации выводится напоминание в журнал).

## Миграция со встроенного MySQL

Конфигурация не меняется — просто установите этот пакет. Старый путь импорта `ErisPulse.Core.storage.mysql` остаётся совместимым шимом на переходный период (устарел), он реэкспортирует этот пакет и не является рекомендуемым способом работы с хранилищем.

Полное описание: документация фреймворка `docs/zh-CN/advanced/storage-backends.md`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Storage-Postgres](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) · [Документация](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-Storage-MySQL/issues)

</div>
