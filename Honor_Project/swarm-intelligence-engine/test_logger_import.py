#!/usr/bin/env python
"""测试 logger 导入问题"""

import sys
print(f"Python 版本: {sys.version}")
print(f"工作目录: {sys.path[0]}")
print("\n开始导入 src.utils.logger 模块...")

try:
    import src.utils.logger as logger_module

    print(f"\n模块导入成功！")
    print(f"模块名称: {logger_module.__name__}")
    print(f"模块文件: {logger_module.__file__}")
    print(f"\n模块属性:")
    for key in sorted(logger_module.__dict__.keys()):
        print(f"  - {key}")

    print(f"\n是否有 'logger' 属性: {hasattr(logger_module, 'logger')}")

    if hasattr(logger_module, 'logger'):
        print(f"logger 对象: {logger_module.logger}")
    else:
        print("\n尝试直接导入 loguru.logger:")
        from loguru import logger as loguru_logger
        print(f"loguru.logger: {loguru_logger}")
        print(f"尝试添加到模块...")
        logger_module.logger = loguru_logger
        print(f"添加后: {hasattr(logger_module, 'logger')}")

except Exception as e:
    print(f"\n导入失败！")
    print(f"错误类型: {type(e).__name__}")
    print(f"错误信息: {e}")
    import traceback
    traceback.print_exc()