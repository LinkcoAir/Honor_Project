"""测试模块"""

print("test_module.py 正在执行...")

from loguru import logger as test_logger

print(f"test_logger 已创建: {id(test_logger)}")

my_var = "hello world"

print(f"my_var 已创建: {my_var}")

__all__ = ["test_logger", "my_var"]