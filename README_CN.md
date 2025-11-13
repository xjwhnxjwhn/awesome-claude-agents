# Awesome Claude Agents - 跨平台使用指南

## 🎯 核心发现

**你的观察完全正确！** 这个项目本质上是：

1. ✅ **Claude Only** - 专为 Claude Code 设计
2. ✅ **但提示词是通用的** - 可以用于任何 LLM
3. ✅ **可以自由提取使用** - MIT 许可证

---

## 📦 本项目实质

### 项目组成

```
awesome-claude-agents/
├── agents/              ← 33 个精心设计的提示词模板
│   ├── core/           ← 通用核心能力（代码审查、性能优化等）
│   ├── specialized/    ← 框架专家（Django, Laravel, React, Vue等）
│   ├── universal/      ← 跨框架专家（API, Backend, Frontend）
│   └── orchestrators/  ← 编排智能体（技术负责人、项目分析）
├── docs/               ← 文档
└── extracted_prompts/  ← （运行 extract_prompts.py 后生成）
```

### 每个 .md 文件的结构

```yaml
---
# Claude Code 专用元数据（可忽略）
name: django-backend-expert
description: ...
tools: Read, Write, Bash
---

# ↓↓↓ 这部分是纯提示词，可用于任何 LLM ↓↓↓
# Django Backend Expert

You are a comprehensive Django backend expert...
[完整的系统提示词 - 2-30KB]
```

**关键点：**
- YAML frontmatter (---之间): Claude Code 特定配置
- Markdown 正文: **通用提示词**，适用于所有 LLM

---

## 🚀 如何提取并在其他 LLM 中使用

### 方法 1: 自动提取（推荐）

```bash
# 克隆项目
git clone https://github.com/vijaythecoder/awesome-claude-agents.git
cd awesome-claude-agents

# 运行提取脚本
python3 extract_prompts.py

# 结果：extracted_prompts/ 目录包含 33 个纯文本提示词文件
ls extracted_prompts/
# django-backend-expert_prompt.txt
# react-component-architect_prompt.txt
# code-reviewer_prompt.txt
# ... 等等
```

### 方法 2: 手动提取

```bash
# 从任何 .md 文件中移除 YAML frontmatter
sed '1,/^---$/d' agents/specialized/django/django-backend-expert.md > my_django_expert.txt
```

---

## 💻 在不同平台使用

### 1️⃣ OpenAI GPT-4 / GPT-4o

```python
import openai
from pathlib import Path

# 读取提示词
prompt = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()

client = openai.OpenAI(api_key='YOUR_API_KEY')

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": prompt},  # ← 使用提取的提示词
        {"role": "user", "content": "Build a REST API for blog"}
    ]
)

print(response.choices[0].message.content)
# ✅ GPT-4 现在是 Django 专家！
```

### 2️⃣ Google Gemini

```python
import google.generativeai as genai

prompt = Path('extracted_prompts/react-component-architect_prompt.txt').read_text()

genai.configure(api_key='YOUR_API_KEY')
model = genai.GenerativeModel(
    model_name='gemini-1.5-pro',
    system_instruction=prompt  # ← 使用提取的提示词
)

response = model.generate_content("Create a modal component")
print(response.text)
# ✅ Gemini 现在是 React 专家！
```

### 3️⃣ Anthropic Claude API

```python
import anthropic

prompt = Path('extracted_prompts/code-reviewer_prompt.txt').read_text()

client = anthropic.Anthropic(api_key='YOUR_API_KEY')
message = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    system=prompt,  # ← 使用提取的提示词
    messages=[{"role": "user", "content": "Review this code..."}]
)

print(message.content[0].text)
# ✅ Claude API 现在是代码审查专家！
```

### 4️⃣ ChatGPT Custom GPT

**步骤：**
1. 访问 https://chat.openai.com/gpts/editor
2. 创建新 GPT
3. 在 "Instructions" 中粘贴提取的提示词
4. 保存

**示例：**
- Django Expert GPT - 使用 `django-backend-expert_prompt.txt`
- React Architect GPT - 使用 `react-component-architect_prompt.txt`
- Code Reviewer GPT - 使用 `code-reviewer_prompt.txt`

### 5️⃣ Cursor / VS Code

**方法 A: .cursorrules**
```bash
# 在项目根目录
cat extracted_prompts/django-backend-expert_prompt.txt > .cursorrules
# Cursor 现在默认是 Django 专家！
```

**方法 B: Chat 中直接使用**
```
在 Cursor Chat 中输入：
"请扮演 Django Backend Expert 角色，你的职责是..."
[粘贴提示词内容]
```

### 6️⃣ 本地模型（Ollama）

```python
import ollama

prompt = Path('extracted_prompts/python-expert_prompt.txt').read_text()

response = ollama.chat(
    model='llama3.1:70b',
    messages=[
        {'role': 'system', 'content': prompt},
        {'role': 'user', 'content': 'Write an async web scraper'}
    ]
)

print(response['message']['content'])
# ✅ 本地运行，完全隐私！
```

---

## 🎯 实际价值

### 你获得了什么？

| 资源 | 数量 | 用途 |
|------|------|------|
| 专家提示词模板 | 33 个 | 任何 LLM 的系统提示词 |
| 框架覆盖 | 6+ | Django, Laravel, Rails, React, Vue, Python... |
| 代码示例 | 数百个 | 每个提示词包含最佳实践代码 |
| 总字数 | ~200K | 久经测试的专业知识 |
| 许可证 | MIT | 完全自由使用 |

### 可以做什么？

✅ **在任何 LLM 中使用**
- GPT-4, Gemini, Claude API, Llama, Qwen 等

✅ **创建专业 AI 助手**
- Custom GPTs, Claude Projects, Gemini Gems

✅ **增强 IDE 能力**
- Cursor, VS Code Copilot, JetBrains AI

✅ **集成到应用中**
- API 调用、LangChain、自定义工具

✅ **本地私密运行**
- Ollama, LM Studio 等本地模型

✅ **学习提示词工程**
- 高质量示例和模式

---

## ⚠️ 需要注意的地方

### 完全兼容的部分（95%）

- ✅ 核心专业知识和指导
- ✅ 架构模式和最佳实践
- ✅ 代码示例和实现
- ✅ 思维方式和方法论
- ✅ 返回格式和结构

### 可能需要轻微调整（5%）

1. **Claude Code 特定引用**
   ```
   原文: "Use @agent-code-reviewer to review"
   适配: "Review the code with security focus"
   ```

2. **工具调用**
   ```
   原文: "Use WebFetch to get documentation"
   适配: 根据目标平台能力调整
   ```

3. **多智能体协调**
   ```
   原文: "Return structured findings for main agent coordination"
   适配: "Return structured findings" （移除 agent 引用）
   ```

**简单适配脚本：**
```python
def adapt_prompt(prompt):
    prompt = prompt.replace('@agent-', '')
    prompt = prompt.replace('main agent coordination', 'structured output')
    return prompt
```

---

## 📊 兼容性对比

| 平台 | 系统提示词 | 长上下文 | 代码生成 | 工具调用 | 文件操作 |
|------|-----------|---------|---------|---------|---------|
| **GPT-4o** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Gemini Pro** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Claude API** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Copilot** | ✅ | ⚠️ | ✅ | ❌ | ✅* |
| **Ollama** | ✅ | ⚠️ | ✅ | ❌ | ❌ |

*通过 IDE 集成

---

## 🎓 最佳实践

### 1. 选择合适的专家

```python
# 根据任务选择
task_to_expert = {
    'django_backend': 'django-backend-expert',
    'react_ui': 'react-component-architect',
    'code_review': 'code-reviewer',
    'api_design': 'api-architect',
    'performance': 'performance-optimizer'
}
```

### 2. 组合多个专家

```python
# 完整工作流：开发 → 审查 → 优化
step1 = llm(system=django_expert, user="Build auth")
step2 = llm(system=code_reviewer, user=f"Review: {step1}")
step3 = llm(system=performance_optimizer, user=f"Optimize: {step1}")
```

### 3. 构建提示词库

```
my_ai_experts/
├── backend/
│   ├── django.txt
│   ├── laravel.txt
│   └── rails.txt
├── frontend/
│   ├── react.txt
│   └── vue.txt
└── core/
    ├── reviewer.txt
    └── optimizer.txt
```

---

## 🔥 高级用法

### 动态专家选择

```python
def auto_select_expert(file_path):
    """根据文件类型自动选择专家"""
    ext_map = {
        '.py': 'python-expert',
        '.js': 'react-component-architect',
        '.tsx': 'react-component-architect',
        '.php': 'laravel-backend-expert',
        '.rb': 'rails-backend-expert'
    }

    ext = Path(file_path).suffix
    expert_name = ext_map.get(ext, 'backend-developer')
    return Path(f'extracted_prompts/{expert_name}_prompt.txt').read_text()

# 使用
prompt = auto_select_expert('views.py')
response = llm(system=prompt, user="Optimize this code")
```

### 与 LangChain 集成

```python
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

django_expert = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()

llm = ChatOpenAI(model='gpt-4o')
messages = [
    SystemMessage(content=django_expert),
    HumanMessage(content="Build a blog API")
]

response = llm(messages)
```

---

## 💡 核心洞察

### ✅ 是的，你完全可以：

1. **提取所有提示词** - 运行 `extract_prompts.py`
2. **在任何 LLM 使用** - GPT, Gemini, Claude, Llama...
3. **创建专业助手** - Custom GPTs, Projects, Gems
4. **集成到工具** - API, LangChain, 自定义应用
5. **IDE 增强** - Cursor, VS Code, JetBrains
6. **本地运行** - Ollama, LM Studio
7. **学习参考** - 研究高质量提示词工程

### 🎁 你得到的是：

**33 个经过实战验证的、高质量专家级提示词模板**

- 总计 ~200,000 字
- 覆盖 6+ 主流框架
- 包含数百个代码示例
- 遵循最新最佳实践
- MIT 许可证，完全自由

### 🚀 与原项目的区别

| 特性 | Claude Code 原项目 | 提取后的提示词 |
|------|-------------------|--------------|
| 多智能体协作 | ✅ 自动协调 | ❌ 需手动协调 |
| 文件操作 | ✅ 直接读写 | ❌ 取决于平台 |
| 专业知识 | ✅ 33 个专家 | ✅ 相同的 33 个 |
| 代码质量 | ✅ 高质量 | ✅ 相同质量 |
| 平台限制 | ⚠️ Claude Only | ✅ 任何 LLM |
| 成本 | ⚠️ Claude 订阅 | ✅ 根据平台 |

---

## 📚 资源链接

- **原项目**: https://github.com/vijaythecoder/awesome-claude-agents
- **提取脚本**: `extract_prompts.py`
- **使用示例**: `examples_usage.py`
- **详细指南**: `PORTABILITY_GUIDE.md`
- **许可证**: MIT License

---

## 🎉 总结

**你的理解完全正确！**

这个项目虽然是 "Claude Only"，但其核心价值——**33 个精心设计的专家提示词**——是完全**平台无关**的。

你可以：
1. ✅ 提取这些提示词
2. ✅ 在任何 LLM 中使用
3. ✅ 集成到任何工具
4. ✅ 完全自由地使用和修改

**这是一个宝贵的提示词工程资源库！**

---

**开始使用：**

```bash
git clone https://github.com/vijaythecoder/awesome-claude-agents.git
cd awesome-claude-agents
python3 extract_prompts.py
python3 examples_usage.py

# 现在你有了 33 个专家提示词，可用于任何 LLM！
```

**祝你使用愉快！** 🚀
