"""
ErisPulse MySQL 存储后端包（aiomysql 异步原生实现）

经 entry-points 组 ``erispulse.driver.storage`` 被框架发现；模块导入时
自注册 ``mysql`` 后端。``ErisPulse.storage.backend = "mysql"`` 启用，
连接参数来自 ``ErisPulse.storage.mysql`` 配置节。
"""

from ErisPulse.Core.storage import register_storage_backend

from .mysql import MySQLConfig, MySQLDialect, MySQLStorage

__version__ = "0.1.2"

register_storage_backend("mysql", MySQLStorage)

__all__ = ["MySQLConfig", "MySQLDialect", "MySQLStorage"]