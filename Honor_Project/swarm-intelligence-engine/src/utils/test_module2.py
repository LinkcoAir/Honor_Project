"""测试模块2 - 模拟 logger.py"""

print("test_module2.py 开始执行...")

import sys
from pathlib import Path
from loguru import logger

print(f"logger 已导入: {id(logger)}")

# 确保logs目录存在
logs_dir = Path(__file__).parent.parent.parent / "logs"
logs_dir.mkdir(exist_ok=True)

print(f"logs_dir: {logs_dir}")

# 移除默认handler
logger.remove()

print("logger.remove() 已执行")

# 终端输出
logger.add(
    sys.stderr,
    level="INFO",
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan> - <level>{message}</level>",
)

print("第一个 logger.add() 已执行")

# 文件输出
logger.add(
    logs_dir / "test_{time:YYYY-MM-DD}.log",
    rotation="00:00",
    retention="30 days",
    level="DEBUG",
    encoding="utf-8",
)

print("第二个 logger.add() 已执行")

__all__ = ["logger"]

print(f"__all__ 已设置: {__all__}")
print(f"模块命名空间中的变量: {list(globals().keys())}")