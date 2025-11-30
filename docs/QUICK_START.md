# 快速开始指南

本指南帮助您快速上手 Claude API 批量处理工作流项目。

## 1. 安装依赖

```bash
pip install -r requirements.txt
```

## 2. 配置 API Key

### 方式 1：使用 .env 文件（推荐）

1. 复制示例文件：
   ```bash
   cp .env.example .env
   ```

2. 编辑 `.env` 文件，填入您的 API Key：
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

### 方式 2：设置环境变量

**Windows PowerShell:**
```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

**Linux/Mac:**
```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```

## 3. 准备输入文件

在 `data/` 目录下创建 `input_tasks.jsonl` 文件：

```jsonl
{"id": "Lit_001", "text": "文本内容...", "task_type": "提取核心理论", "constraints": "简洁明了"}
{"id": "Lit_002", "text": "文本内容...", "task_type": "总结观点", "constraints": "不超过100字"}
```

或使用示例文件：
```bash
# 示例文件已存在于 data/input_tasks.example.jsonl
```

## 4. 运行处理

### 方式 1：使用命令行（推荐）

```bash
# 使用默认配置
python main.py

# 使用自定义输入输出文件
python main.py -i data/input_tasks.jsonl -o output/results.jsonl

# 使用自定义模型和参数
python main.py --model claude-3-opus-20240229 --temperature 0.2

# 流式处理大文件
python main.py --stream
```

### 方式 2：使用快速开始示例

```bash
python examples/quick_start.py
```

### 方式 3：使用完整示例

```bash
python examples/example.py
```

## 5. 查看结果

处理完成后，结果会保存在 `output/` 目录下（或您指定的输出路径）。

## 常用命令

```bash
# 测试环境变量配置
python examples/test_env_config.py

# 查看帮助
python main.py --help

# 查看项目结构
cat docs/PROJECT_STRUCTURE.md
```

## 下一步

- 查看 [README.md](../README.md) 了解完整功能
- 查看 [examples/README.md](../examples/README.md) 了解示例用法
- 查看 [docs/PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) 了解项目结构

