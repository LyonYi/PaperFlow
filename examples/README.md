# 示例说明

本目录包含各种使用示例，帮助您快速上手 Claude API 批量处理工作流。

## 快速开始

### 1. 设置环境变量

在运行示例之前，请先设置您的 API Key：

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

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行示例

```bash
# Claude API 示例
python examples/example.py

# DeepSeek API 示例
python examples/deepseek_example.py
```

## 示例说明

### 示例 1：基本使用方式

演示如何使用 `TaskProcessor` 进行批量处理，这是最常用的方式。

**特点：**
- 自动读取输入文件
- 批量处理所有任务
- 显示处理进度
- 保存结果到输出文件

### 示例 2：处理单个任务

演示如何直接使用 `AnthropicAPIClient` 处理单个任务。

**适用场景：**
- 只需要处理少量任务
- 需要精细控制每个任务
- 集成到其他系统中

### 示例 3：自定义配置

演示如何自定义模型参数、系统提示词等配置。

**可自定义项：**
- 模型选择（claude-3-opus, claude-3-sonnet 等）
- 温度参数（控制创造性）
- 最大输出长度
- 系统提示词

### 示例 4：流式处理模式

演示如何使用流式模式处理大文件，节省内存。

**优势：**
- 内存友好，适合处理大量任务
- 边处理边写入，实时保存结果
- 即使中断也能保留已处理的结果

### 示例 5：文件操作

演示如何使用 `FileHandler` 进行文件读写操作。

**功能：**
- 读取 JSON Lines 文件
- 写入结果文件
- 迭代读取（内存友好）

## 输入文件格式

输入文件应为 JSON Lines 格式（`.jsonl`），每行一个 JSON 对象：

```json
{"id": "Lit_001", "text": "文本内容", "task_type": "任务类型", "constraints": "约束条件"}
{"id": "Lit_002", "text": "文本内容", "task_type": "任务类型", "constraints": "约束条件"}
```

**字段说明：**
- `id` (必需): 任务唯一标识符
- `text` (必需): 待处理的原始文本
- `task_type` (可选): 任务类型，默认为 "请总结核心观点"
- `constraints` (可选): 约束条件，默认为 "无特殊约束"
- `goal` (可选): 任务目标
- `metadata` (可选): 额外的元数据

## 输出文件格式

输出文件也是 JSON Lines 格式，每行包含一个任务的结果：

```json
{"id": "Lit_001", "status": "Success", "task_type": "提取核心理论", "result_text": "处理结果..."}
{"id": "Lit_002", "status": "Failed", "error": "错误信息"}
```

**字段说明：**
- `id`: 任务 ID
- `status`: 处理状态（"Success", "Failed", "Error"）
- `task_type`: 任务类型（如果成功）
- `result_text`: 处理结果文本（如果成功）
- `error`: 错误信息（如果失败）

## 常见问题

### Q: 如何选择模型？

A: 
- `claude-3-opus-20240229`: 最强大，适合复杂任务，但速度较慢、成本较高
- `claude-3-sonnet-20240229`: 平衡性能和成本，适合大多数任务（推荐）
- `claude-3-haiku-20240307`: 最快最便宜，适合简单任务

### Q: 温度参数如何设置？

A:
- `0.0 - 0.2`: 学术总结、提取信息（推荐）
- `0.3 - 0.5`: 一般性分析
- `0.6 - 0.8`: 创意写作、初稿撰写

### Q: 如何处理大量任务？

A: 使用流式处理模式（`stream_mode=True`），可以：
- 节省内存
- 实时保存结果
- 支持中断后继续处理

### Q: 遇到 API 速率限制怎么办？

A: 可以在代码中添加重试逻辑和延迟：

```python
import time

for task in tasks:
    try:
        result = api_client.process_task(task)
    except Exception as e:
        if "rate limit" in str(e).lower():
            time.sleep(60)  # 等待 60 秒后重试
            result = api_client.process_task(task)
```

## DeepSeek API 示例

项目还包含 DeepSeek API 的示例，演示如何使用 DeepSeek 的 API 进行批量处理。

### 运行 DeepSeek 示例

```bash
python examples/deepseek_example.py
```

### DeepSeek 示例特点

- 使用 OpenAI 兼容的 API 格式
- 支持 `deepseek-reasoner` 等模型
- 与 Claude API 示例使用相同的接口和流程
- 包含 4 个演示场景

### DeepSeek API 配置

DeepSeek 示例使用以下配置（可在代码中修改）：
- API Key: `sk-774a7a4c3ad944afbd94734661e0eb38`
- Base URL: `https://api.deepseek.com`
- Model: `deepseek-reasoner`

## 更多资源

- 查看 `README.md` 了解完整的工作流程
- 查看源代码了解实现细节
- 访问 [Anthropic API 文档](https://docs.anthropic.com/) 了解更多 API 功能
- 访问 [DeepSeek API 文档](https://platform.deepseek.com/api-docs/) 了解 DeepSeek API

