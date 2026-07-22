"""统一日志系统——基于loguru"""

import sys
from pathlib import Path
from loguru import logger

# 确保logs目录存在
logs_dir = Path(__file__).parent.parent.parent / "logs"
logs_dir.mkdir(exist_ok=True)

# 移除默认handler
logger.remove()

# 终端输出——开发时实时看
logger.add(
    sys.stderr,
    level="INFO",
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
)

# 文件输出——事后查
logger.add(
    logs_dir / "engine_{time:YYYY-MM-DD}.log",
    rotation="00:00",  # 每天午夜自动切新文件
    retention="30 days",  # 保留最近30天
    level="DEBUG",
    encoding="utf-8",
)

__all__ = ["logger"]