# 项目结构说明

本文档详细说明了项目的目录结构和各文件的用途。

## 目录结构

```
AI_api_project/
├── src/                          # 源代码目录
│   ├── __init__.py              # 包初始化文件
│   ├── models.py                # 数据模型（Task, TaskResult）
│   ├── file_handler.py          # 文件处理类
│   ├── api_client.py            # API 客户端封装类
│   └── task_processor.py        # 任务处理器类
│
├── examples/                     # 示例目录
│   ├── example.py               # 功能演示示例（7个场景）
│   ├── quick_start.py            # 快速开始示例
│   ├── test_env_config.py       # 环境变量配置测试
│   └── README.md                # 示例说明文档
│
├── tests/                        # 测试目录
│   └── __init__.py              # 包初始化文件
│
├── docs/                         # 文档目录
│   ├── PROJECT_STRUCTURE.md     # 项目结构说明（本文件）
│   └── *.md                     # 其他项目文档
│
├── data/                         # 数据目录
│   └── input_tasks.example.jsonl  # 示例输入文件
│
├── output/                       # 输出目录（生成的文件）
│   └── .gitkeep                 # 保持目录结构（内容被 .gitignore 忽略）
│
├── config.py                     # 配置管理类
├── main.py                       # 主入口文件（命令行接口）
├── requirements.txt              # 依赖管理
├── .env.example                  # 环境变量示例
├── .gitignore                    # Git 忽略文件
└── README.md                     # 项目主文档
```

## 目录说明

### `src/` - 源代码目录

包含项目的核心源代码，采用面向对象设计，高内聚低耦合：

- **`models.py`**: 定义数据模型
  - `Task`: 任务数据模型
  - `TaskResult`: 任务结果数据模型

- **`file_handler.py`**: 文件处理模块
  - `FileHandler`: 负责 JSON Lines 文件的读写操作

- **`api_client.py`**: API 客户端模块
  - `AnthropicAPIClient`: 封装 Anthropic API 调用逻辑

- **`task_processor.py`**: 任务处理模块
  - `TaskProcessor`: 协调整个批量处理流程

### `examples/` - 示例目录

包含各种使用示例和演示代码：

- **`quick_start.py`**: 最简单的使用示例，适合快速测试
- **`example.py`**: 完整的功能演示，包含 7 个不同场景
- **`test_env_config.py`**: 环境变量配置测试脚本
- **`README.md`**: 详细的示例说明文档

### `tests/` - 测试目录

用于存放单元测试和集成测试（当前为空，可扩展）。

### `docs/` - 文档目录

存放项目相关文档：

- **`PROJECT_STRUCTURE.md`**: 项目结构说明（本文件）
- 其他项目文档和指南

### `data/` - 数据目录

存放输入数据文件：

- **`input_tasks.example.jsonl`**: 示例输入文件，展示 JSON Lines 格式

### `output/` - 输出目录

存放程序生成的输出文件：

- 所有 `.jsonl` 输出文件会保存在此目录
- 目录内容被 `.gitignore` 忽略，不会提交到版本控制

### 根目录文件

- **`config.py`**: 配置管理类，集中管理所有配置项
- **`main.py`**: 主入口文件，提供命令行接口
- **`requirements.txt`**: Python 依赖列表
- **`.env.example`**: 环境变量配置示例
- **`.gitignore`**: Git 忽略规则
- **`README.md`**: 项目主文档，包含快速开始指南

## 文件命名规范

1. **Python 文件**: 使用小写字母和下划线（snake_case）
2. **目录名**: 使用小写字母，复数形式（如 `examples`, `tests`）
3. **数据文件**: 使用描述性名称，示例文件添加 `.example` 后缀

## 导入路径

### 从项目根目录运行

所有示例文件都配置了正确的导入路径，可以从项目根目录直接运行：

```bash
# 从项目根目录运行
python examples/quick_start.py
python examples/example.py
python main.py
```

### 在代码中导入

```python
# 从项目根目录导入
from config import Config
from src.api_client import AnthropicAPIClient
from src.file_handler import FileHandler
from src.task_processor import TaskProcessor
from src.models import Task, TaskResult
```

## 最佳实践

1. **源代码**: 放在 `src/` 目录，保持模块化
2. **示例代码**: 放在 `examples/` 目录，便于学习和参考
3. **测试代码**: 放在 `tests/` 目录，与源代码分离
4. **文档**: 放在 `docs/` 目录，保持项目根目录整洁
5. **数据文件**: 放在 `data/` 目录，示例文件添加 `.example` 后缀
6. **输出文件**: 放在 `output/` 目录，避免污染项目结构

## 版本控制

以下文件和目录会被 Git 忽略：

- `__pycache__/` - Python 缓存文件
- `.env` - 环境变量文件（包含敏感信息）
- `output/*.jsonl` - 输出文件（保留目录结构）
- `*.pyc`, `*.pyo` - Python 编译文件
- `.venv/`, `venv/` - 虚拟环境

## 扩展建议

如果需要添加新功能，建议：

1. **新模块**: 添加到 `src/` 目录
2. **新示例**: 添加到 `examples/` 目录
3. **新测试**: 添加到 `tests/` 目录
4. **新文档**: 添加到 `docs/` 目录

保持目录结构清晰，便于维护和扩展。

