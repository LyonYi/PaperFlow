# Claude API 批量处理工作流指南：加速学术研究

本指南详细介绍了如何利用 Claude 的 API 接口进行批量任务处理，以实现对 Zotero 和 Obsidian 中大量学术资料的高效分析。

## 一、为什么选择 API 接口进行批量处理？

Web 界面适用于单次、交互式的任务。但当您需要处理数百份文件或执行重复性任务时，API 接口具有以下优势：

1. **自动化（Automation）**：允许您编写脚本，自动读取文件、调用模型、保存结果，无需手动复制粘贴。
2. **高效率（Efficiency）**：可在后台同时处理多个任务（并发或异步处理）。
3. **定制化（Customization）**：精确控制输入格式、输出格式、模型参数（如温度、停止词）。
4. **长任务处理**：更稳定地处理需要较长运行时间或更大上下文窗口的任务。

## 二、批量处理前的准备工作（Prerequisites）

在开始编写脚本之前，您需要准备以下资源：

1. **API Key**：从 Anthropic 官方平台获取您的 Claude API 密钥。
2. **编程环境**：推荐使用 Python，因为其拥有成熟的生态系统和数据处理库（如 Pandas）。
3. **Anthropic SDK**：安装官方提供的 Python 库 (`pip install anthropic`)。
4. **结构化输入数据**：将您要批量处理的内容整理成结构化的文件格式，例如 CSV 或 JSON Lines（推荐）。

### 文件格式对比

| 文件格式 | 优势 | 适用场景 |
|---------|------|---------|
| JSON Lines (.jsonl) | 最适合 AI 批量处理，每行是一个独立的 JSON 对象，包含任务所需的所有字段（如 id, prompt, data）。 | 批量文献摘要生成原子化笔记。 |
| CSV (.csv) | 适用于结构简单、字段统一的任务（如批量润色标题、生成关键词）。 | 批量处理表格数据。 |

## 三、批量处理工作流程（Workflow）

典型的 API 批量处理流程分为四个核心步骤：

### 步骤 1：读取输入文件（Read Input）

使用 Python 脚本读取结构化的输入文件（例如 `input_data.jsonl`）。每行（或每条记录）将被视为一个独立的 API 调用任务。

**input_data.jsonl 示例：**

```jsonl
{"id": "Lit_001", "text": "阿帕杜莱在《物的社会生命》中强调...", "goal": "提取核心理论"}
{"id": "Lit_002", "text": "塔拉韦拉行会规章明确规定了...", "goal": "总结规训机制"}
// ... 更多任务
```

### 步骤 2：构造完整的 Prompt

在循环中，针对每一条记录，利用提示工程原则构造完整的 API 请求。这通常包括：

- **System Prompt (系统指令)**：定义 Claude 的角色（如"你是一位高级艺术史学者"）。
- **User Prompt (用户查询)**：包含本次任务的目标和待处理的数据。

### 步骤 3：调用 Claude API (API Call)

使用 Anthropic SDK 在循环内调用 `client.messages.create` 方法。

**关键参数设置：**

- `model`：选择合适的模型（如 `claude-3-opus-20240229` 或 `claude-3-sonnet-20240229`）。
- `temperature`：控制创造性。学术总结推荐较低值（0.0 - 0.2），初稿撰写可适当提高（0.5 - 0.7）。
- `max_tokens`：设置最大输出长度，防止生成过多冗余内容。

### 步骤 4：处理并保存结果（Write Output）

接收 API 返回的 JSON 响应，提取生成的文本，并将其与原始 ID 捆绑，写入新的输出文件（例如 `output_results.jsonl`）。

## 四、概念性 Python 批量处理代码示例

下面的代码展示了如何遍历一个 JSON Lines 文件，并使用 Claude API 批量执行"概念提取"任务。

> **注意**：此代码为概念性演示，您需要替换为 Anthropic 官方 SDK 的实际调用语法，并设置您的 API Key。

```python
import json
import os
from anthropic import Anthropic

# 注意：确保已安装 anthropic 库：pip install anthropic

# --- 脚本配置 ---
INPUT_FILE = 'input_tasks.jsonl'
OUTPUT_FILE = 'output_results.jsonl'
MODEL_NAME = 'claude-3-sonnet-20240229'  # 适用于大多数总结任务
SYSTEM_PROMPT = (
    "你是一位专业的学术研究助理。你的任务是严格遵循用户提供的'task_type'和'constraints'，"
    "基于提供的原始文本进行分析和撰写。请确保输出内容严谨、符合学术风格。"
)
# --- 脚本配置结束 ---

# 假设 API KEY 已经设置在环境变量中
try:
    client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
except Exception as e:
    print(f"API 客户端初始化失败: {e}. 请确保设置了有效的 ANTHROPIC_API_KEY 环境变量。")
    client = None  # 如果没有 Key，客户端将为 None


def process_single_task(task: dict) -> dict:
    """调用 Claude API 处理单个任务并返回结果字典"""
    if not client:
        return {"id": task.get('id'), "status": "Failed", "result": "API 客户端未初始化"}
    
    task_id = task.get('id', 'unknown_id')
    raw_text = task.get('text', '')
    task_type = task.get('task_type', '请总结核心观点')
    constraints = task.get('constraints', '无特殊约束')
    
    if not raw_text:
        return {"id": task_id, "status": "Error", "result": "原始文本为空"}
    
    # 构造用户查询 (User Prompt)
    user_query = f"""
请执行以下任务：【{task_type}】
约束和要求：{constraints}
--- 原始文本 ---
{raw_text}
"""
    
    try:
        # 步骤 3: 调用 Claude API
        response = client.messages.create(
            model=MODEL_NAME,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user_query}],
            max_tokens=4096,  # 允许较长的学术输出
            temperature=0.1
        )
        
        # 提取结果文本
        result_text = response.content[0].text if response.content else ""
        
        return {
            "id": task_id,
            "status": "Success",
            "task_type": task_type,
            "result_text": result_text
        }
    except Exception as e:
        # 错误处理，如 API 速率限制、网络问题等
        return {"id": task_id, "status": "Failed", "error": str(e)}


def main():
    if not os.path.exists(INPUT_FILE):
        print(f"错误：输入文件 {INPUT_FILE} 未找到。请创建 JSON Lines 文件。")
        return
    
    tasks = []
    try:
        # 步骤 1: 读取输入文件
        with open(INPUT_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                tasks.append(json.loads(line.strip()))
    except json.JSONDecodeError as e:
        print(f"JSON 解析错误：{e}")
        return
    
    print(f"成功读取 {len(tasks)} 个任务。开始批量处理...")
    
    results = []
    for task in tasks:
        # 步骤 2/3 循环调用 API
        result = process_single_task(task)
        results.append(result)
        print(f"[{task.get('id', '...')}] 状态: {result.get('status')}")
    
    # 步骤 4: 将结果写入输出文件
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for result in results:
            f.write(json.dumps(result, ensure_ascii=False) + '\n')
    
    print(f"\n所有任务处理完成。结果已保存到 {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
```
