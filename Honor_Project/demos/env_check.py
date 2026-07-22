"""
环境检查脚本 - 一键验证实验环境是否就绪
运行方式：python env_check.py
"""

import sys


def check_python():
    """检查 Python 版本"""
    print("=" * 50)
    print("[1/7] Python 环境")
    print("=" * 50)
    print(f"Python 版本: {sys.version}")
    print()


def check_pytorch():
    """检查 PyTorch 和 CUDA"""
    print("=" * 50)
    print("[2/7] PyTorch 环境")
    print("=" * 50)
    try:
        import torch
        print(f"PyTorch 版本: {torch.__version__}")
        print(f"CUDA 可用: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"CUDA 版本: {torch.version.cuda}")
            print(f"GPU 名称: {torch.cuda.get_device_name(0)}")
        else:
            print("CUDA 版本: N/A")
            print("GPU 名称: N/A")
    except ImportError as e:
        print(f"错误: 无法导入 PyTorch - {e}")
    print()


def check_pyg():
    """检查 PyTorch Geometric"""
    print("=" * 50)
    print("[3/7] PyTorch Geometric 环境")
    print("=" * 50)
    try:
        import torch_geometric
        print(f"PyG 版本: {torch_geometric.__version__}")

        # 创建测试图数据
        from torch_geometric.data import Data
        import torch

        # 简单的图：3个节点，4条边
        edge_index = torch.tensor([[0, 1, 1, 2],
                                   [1, 0, 2, 1]], dtype=torch.long)
        x = torch.randn(3, 16)  # 3个节点，每个16维特征
        data = Data(x=x, edge_index=edge_index)

        print(f"测试图创建成功: 节点数={data.num_nodes}, 边数={data.num_edges}")
    except ImportError as e:
        print(f"错误: 无法导入 PyTorch Geometric - {e}")
    except Exception as e:
        print(f"错误: 创建测试图失败 - {e}")
    print()


def check_z3():
    """检查 Z3 求解器"""
    print("=" * 50)
    print("[4/7] Z3 环境")
    print("=" * 50)
    try:
        from z3 import Solver, Int, sat

        s = Solver()
        x = Int('x')
        s.add(x > 0, x < 10)  # 添加可满足的约束
        result = s.check()

        if result == sat:
            print(f"Z3 求解器正常: 约束检查结果 = {result}")
        else:
            print(f"警告: Z3 返回非预期结果 = {result}")
    except ImportError as e:
        print(f"错误: 无法导入 Z3 - {e}")
    except Exception as e:
        print(f"错误: Z3 测试失败 - {e}")
    print()


def check_openai():
    """检查 OpenAI 客户端"""
    print("=" * 50)
    print("[5/7] OpenAI 环境")
    print("=" * 50)
    try:
        from openai import OpenAI
        print("OpenAI 包导入成功")
        # 不真正创建客户端，只验证导入
        print("提示: 实际使用前需设置 OPENAI_API_KEY 环境变量")
    except ImportError as e:
        print(f"错误: 无法导入 OpenAI - {e}")
    print()


def check_chromadb():
    """检查 ChromaDB"""
    print("=" * 50)
    print("[6/7] ChromaDB 环境")
    print("=" * 50)
    try:
        import chromadb
        print(f"ChromaDB 版本: {chromadb.__version__}")
    except ImportError as e:
        print(f"错误: 无法导入 ChromaDB - {e}")
    except AttributeError:
        # 某些版本可能没有 __version__
        print("ChromaDB 包导入成功")
    print()


def check_redis():
    """检查 Redis 连接"""
    print("=" * 50)
    print("[7/7] Redis 环境")
    print("=" * 50)
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, decode_responses=True)
        result = r.ping()
        if result:
            print(f"Redis 连接成功: PING 返回 {result}")
    except ImportError as e:
        print(f"错误: 无法导入 Redis - {e}")
    except redis.exceptions.ConnectionError:
        print("警告: Redis 未运行 (无法连接 localhost:6379)")
    except Exception as e:
        print(f"警告: Redis 未运行 - {e}")
    print()


def main():
    print("\n" + "=" * 50)
    print("   实验环境检查工具")
    print("=" * 50 + "\n")

    check_python()
    check_pytorch()
    check_pyg()
    check_z3()
    check_openai()
    check_chromadb()
    check_redis()

    print("=" * 50)
    print("   环境检查完成")
    print("=" * 50)


if __name__ == "__main__":
    main()