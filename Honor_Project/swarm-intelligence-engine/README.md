# Swarm Intelligence Engine

面向超长程复杂任务的动态异构群体智能架构与深度协同推理技术

挑战杯揭榜挂帅 **XH-202631**（荣耀终端股份有限公司）

## 快速启动

```bash
# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 填入你的 API Key

# 启动开发服务器
uvicorn src.main:app --reload
```

## 项目结构

src/              # 源代码
  orchestrator/   # 任务编排引擎
  agents/         # 智能体池
  communication/  # 通信协议
  memory/         # 记忆系统
  ...
config/           # 配置管理
tests/            # 测试
docs/             # 文档