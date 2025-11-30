# Claude API 批量处理工作流

一个面向对象的 Python 工具，用于批量处理学术文献和文本分析任务，支持从 JSON Lines 文件读取任务，调用 Claude API 进行处理，并将结果保存到输出文件。

## 特性

- 🎯 **面向对象设计**：高内聚低耦合的模块化架构
- 📦 **易于使用**：简洁的 API，支持命令行和编程接口
- 🔄 **流式处理**：支持大文件处理，内存友好
- ⚙️ **灵活配置**：可自定义模型、温度、提示词等参数
- 📊 **进度跟踪**：实时显示处理进度和结果统计
- 🛡️ **错误处理**：完善的异常处理和错误报告

## 项目结构

```
AI_api_project/
├── src/                      # 源代码目录
│   ├── __init__.py          # 包初始化文件
│   ├── models.py            # 数据模型（Task, TaskResult）
│   ├── file_handler.py      # 文件处理类
│   ├── api_client.py        # API 客户端封装类
│   └── task_processor.py    # 任务处理器类
├── examples/                 # 示例目录
│   ├── __init__.py          # 包初始化文件
│   ├── example.py           # 功能演示示例
│   ├── quick_start.py       # 快速开始示例
│   ├── test_env_config.py   # 环境变量配置测试
│   └── README.md            # 示例说明文档
├── tests/                    # 测试目录
│   └── __init__.py          # 包初始化文件
├── docs/                     # 文档目录
│   └── *.md                 # 项目文档
├── data/                     # 数据目录
│   └── input_tasks.example.jsonl  # 示例输入文件
├── output/                   # 输出目录（生成的文件）
│   └── .gitkeep             # 保持目录结构
├── config.py                # 配置管理类
├── main.py                  # 主入口文件（命令行接口）
├── requirements.txt         # 依赖管理
├── .env.example            # 环境变量示例
├── .gitignore              # Git 忽略文件
└── README.md               # 项目文档
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 设置 API Key

项目支持多种方式设置配置，优先级从高到低：
1. 命令行参数
2. 系统环境变量
3. `.env` 文件（推荐）
4. 代码默认值

#### 方式 1：使用 .env 文件（推荐）

1. 复制 `.env.example` 为 `.env`：
   ```bash
   cp .env.example .env
   ```

2. 编辑 `.env` 文件，填入您的 API Key：
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

3. 可选：设置其他配置项：
   ```
   ANTHROPIC_MODEL=claude-3-sonnet-20240229
   ANTHROPIC_MAX_TOKENS=4096
   ANTHROPIC_TEMPERATURE=0.1
   ANTHROPIC_SYSTEM_PROMPT=你是一位专业的学术研究助理...
   ```

#### 方式 2：设置系统环境变量

**Windows PowerShell:**
```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

**Windows CMD:**
```cmd
set ANTHROPIC_API_KEY=your_api_key_here
```

**Linux/Mac:**
```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```

#### 测试配置

运行测试脚本检查配置是否正确：
```bash
python examples/test_env_config.py
```

### 3. 准备输入文件

在 `data/` 目录下创建 `input_tasks.jsonl` 文件，格式如下：

```jsonl
{"id": "Lit_001", "text": "文本内容...", "task_type": "提取核心理论", "constraints": "简洁明了"}
{"id": "Lit_002", "text": "文本内容...", "task_type": "总结观点", "constraints": "不超过100字"}
```

### 4. 运行处理

**方式 1：使用命令行（推荐）**

```bash
python main.py
```

**方式 2：使用快速开始脚本**

```bash
python quick_start.py
```

**方式 3：使用功能演示**

```bash
python example.py
```

## 使用示例

### 基本使用

```python
from config import Config
from src.api_client import AnthropicAPIClient
from src.file_handler import FileHandler
from src.task_processor import TaskProcessor

# 初始化组件
api_client = AnthropicAPIClient(api_key=Config.get_api_key())
file_handler = FileHandler()
processor = TaskProcessor(api_client=api_client, file_handler=file_handler)

# 批量处理
results = processor.process_batch(
    input_file="input_tasks.jsonl",
    output_file="output_results.jsonl",
    stream_mode=False
)
```

### 处理单个任务

```python
from src.models import Task
from src.api_client import AnthropicAPIClient

api_client = AnthropicAPIClient(api_key="your_api_key")

task = Task(
    id="task_001",
    text="待分析的文本内容",
    task_type="提取核心观点",
    constraints="简洁明了"
)

result = api_client.process_task(task)
print(result.result_text)
```

### 自定义配置

```python
api_client = AnthropicAPIClient(
    api_key="your_api_key",
    model="claude-3-opus-20240229",  # 使用 Opus 模型
    system_prompt="你是一位专业的学术研究助理...",
    max_tokens=2048,
    temperature=0.2
)
```

### 流式处理（适合大文件）

```python
results = processor.process_batch(
    input_file="large_input.jsonl",
    output_file="output.jsonl",
    stream_mode=True  # 启用流式模式
)
```

## 命令行参数

```bash
python main.py [选项]

选项:
  -i, --input FILE        输入文件路径（默认: input_tasks.jsonl）
  -o, --output FILE       输出文件路径（默认: output_results.jsonl）
  -m, --model MODEL       模型名称（默认: claude-3-sonnet-20240229）
  --max-tokens N          最大输出 token 数（默认: 4096）
  -t, --temperature F     温度参数（默认: 0.1）
  --system-prompt TEXT    自定义系统提示词
  --stream                使用流式处理模式
  -q, --quiet             静默模式，不显示进度
  -h, --help              显示帮助信息
```

**示例：**

```bash
# 使用自定义输入输出文件
python main.py -i my_input.jsonl -o my_output.jsonl

# 使用 Opus 模型，提高温度
python main.py --model claude-3-opus-20240229 --temperature 0.3

# 流式处理大文件
python main.py --stream
```

## 输入文件格式

输入文件应为 JSON Lines 格式（`.jsonl`），每行一个 JSON 对象：

```json
{
  "id": "Lit_001",                    // 必需：任务唯一标识符
  "text": "待处理的原始文本...",        // 必需：原始文本内容
  "task_type": "提取核心理论",          // 可选：任务类型
  "constraints": "简洁明了，不超过100字", // 可选：约束条件
  "goal": "提取核心理论",               // 可选：任务目标
  "metadata": {}                       // 可选：额外元数据
}
```

## 输出文件格式

输出文件也是 JSON Lines 格式：

```json
{
  "id": "Lit_001",
  "status": "Success",                 // Success, Failed, Error
  "task_type": "提取核心理论",
  "result_text": "处理结果文本...",
  "error": null                        // 仅在失败时存在
}
```

## 架构设计

### 模块说明

- **`models.py`**：定义 `Task` 和 `TaskResult` 数据模型
- **`file_handler.py`**：负责 JSON Lines 文件的读写操作
- **`api_client.py`**：封装 Anthropic API 调用逻辑
- **`task_processor.py`**：协调整个处理流程
- **`config.py`**：集中管理配置项

### 设计原则

- **单一职责**：每个类只负责一个功能
- **依赖注入**：通过构造函数注入依赖，便于测试和扩展
- **接口清晰**：模块间通过明确的接口交互
- **错误处理**：完善的异常处理和错误报告

## 示例文件

项目包含多个示例文件：

- **`examples/quick_start.py`**：最简单的使用示例
- **`examples/example.py`**：完整的功能演示，包含 7 个不同场景（Claude API）
- **`examples/deepseek_example.py`**：DeepSeek API 示例，包含 4 个演示场景
- **`examples/test_env_config.py`**：环境变量配置测试脚本
- **`data/input_tasks.example.jsonl`**：示例输入文件
- **`examples/README.md`**：详细的示例说明文档

运行示例：

```bash
# 快速开始
python examples/quick_start.py

# Claude API 完整示例（交互式选择）
python examples/example.py

# DeepSeek API 示例（交互式选择）
python examples/deepseek_example.py

# 测试环境变量配置
python examples/test_env_config.py
```

## 常见问题

### Q: 如何选择模型？

- **claude-3-opus-20240229**：最强大，适合复杂任务，但速度较慢、成本较高
- **claude-3-sonnet-20240229**：平衡性能和成本，适合大多数任务（推荐）
- **claude-3-haiku-20240307**：最快最便宜，适合简单任务

### Q: 温度参数如何设置？

- **0.0 - 0.2**：学术总结、提取信息（推荐）
- **0.3 - 0.5**：一般性分析
- **0.6 - 0.8**：创意写作、初稿撰写

### Q: 如何处理大量任务？

使用流式处理模式（`stream_mode=True`）：
- 节省内存
- 实时保存结果
- 支持中断后继续处理

### Q: 遇到 API 速率限制怎么办？

可以在代码中添加重试逻辑和延迟，或使用异步处理。

### Q: 如何配置环境变量？

项目支持从 `.env` 文件读取配置（推荐方式）：

1. **安装 python-dotenv**：
   ```bash
   pip install python-dotenv
   ```

2. **创建 .env 文件**：
   ```bash
   cp .env.example .env
   ```

3. **编辑 .env 文件**，设置您的配置：
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ANTHROPIC_MODEL=claude-3-sonnet-20240229
   ANTHROPIC_MAX_TOKENS=4096
   ANTHROPIC_TEMPERATURE=0.1
   ```

4. **测试配置**：
   ```bash
   python examples/test_env_config.py
   ```

配置优先级：命令行参数 > 环境变量 > .env 文件 > 默认值

## 开发

### 运行测试

```bash
# 检查代码风格
flake8 src/

# 运行类型检查
mypy src/
```

### 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

本项目采用 MIT 许可证。

## 相关资源

- [Anthropic API 文档](https://docs.anthropic.com/)
- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python)
- [JSON Lines 格式说明](http://jsonlines.org/)

## 更新日志

### v1.0.0
- 初始版本
- 实现基本的批量处理功能
- 支持流式处理模式
- 完整的错误处理和进度跟踪

