# 跨平台使用指南 | Cross-Platform Usage Guide

## 📌 核心发现

**这些提示词是平台无关的！** 虽然项目专为 Claude Code 设计，但每个智能体的核心提示词都可以直接用于：

- ✅ OpenAI GPT-4 / GPT-4 Turbo / GPT-4o
- ✅ Google Gemini Pro / Ultra
- ✅ Anthropic Claude (Web / API)
- ✅ Microsoft Copilot
- ✅ 任何支持系统提示词的 LLM

---

## 🔄 提取步骤

### 1. 自动提取（推荐）

```bash
python3 extract_prompts.py
# 所有提示词将保存到 extracted_prompts/ 目录
```

### 2. 手动提取

从任何 `.md` 文件中：
```
删除 YAML frontmatter（--- 到 --- 之间的内容）
保留其余的 Markdown 内容
```

---

## 💻 在不同平台使用

### 🤖 OpenAI GPT-4 / GPT-4o

```python
import openai
from pathlib import Path

# 读取提示词
prompt = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()

# 使用 GPT-4
response = openai.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": prompt},
        {"role": "user", "content": "Build a Django authentication system with JWT"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

### 🌟 Google Gemini

```python
import google.generativeai as genai

# 读取提示词
prompt = Path('extracted_prompts/react-component-architect_prompt.txt').read_text()

# 配置 Gemini
genai.configure(api_key='YOUR_API_KEY')
model = genai.GenerativeModel(
    model_name='gemini-1.5-pro',
    system_instruction=prompt  # ✅ 作为系统指令
)

# 生成响应
response = model.generate_content("Create a reusable modal component with React hooks")
print(response.text)
```

### 🎭 Anthropic Claude API

```python
import anthropic

# 读取提示词
prompt = Path('extracted_prompts/code-reviewer_prompt.txt').read_text()

# 使用 Claude
client = anthropic.Anthropic(api_key='YOUR_API_KEY')
message = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    system=prompt,  # ✅ 作为系统消息
    messages=[
        {"role": "user", "content": "Review this authentication code for security issues: [code here]"}
    ]
)

print(message.content[0].text)
```

### 🔧 Cursor / VS Code (Copilot)

**方法 1：直接粘贴**
```
1. 打开 Cursor 或 VS Code
2. 在 chat 中粘贴提示词前缀：
   "Acting as a Django Backend Expert with the following expertise..."
   [粘贴提取的提示词]
3. 然后提问
```

**方法 2：使用 .cursorrules / .github/copilot-instructions.md**
```markdown
<!-- .cursorrules -->
# Django Backend Expert

[粘贴 django-backend-expert_prompt.txt 的内容]

# Instructions
When working with Django code, apply the above expertise.
```

### 🦙 Ollama / 本地模型

```python
import ollama

# 读取提示词
prompt = Path('extracted_prompts/python-expert_prompt.txt').read_text()

# 使用本地模型
response = ollama.chat(
    model='llama3.1:70b',
    messages=[
        {'role': 'system', 'content': prompt},
        {'role': 'user', 'content': 'Write a Python async web scraper'}
    ]
)

print(response['message']['content'])
```

---

## 🎯 实际应用场景

### 场景 1: Cursor 中的 Django 开发

```bash
# 1. 提取 Django 相关提示词
cat extracted_prompts/django-backend-expert_prompt.txt > .cursorrules

# 2. 在 Cursor 中开发时，AI 自动应用这些专业知识
# 你的 Django 代码将遵循最佳实践！
```

### 场景 2: ChatGPT Custom GPTs

```
1. 进入 ChatGPT
2. 创建 Custom GPT
3. 在 "Instructions" 中粘贴提取的提示词
4. 保存为 "Django Backend Expert GPT"

现在你有了一个专业的 Django 开发助手！
```

### 场景 3: API 集成到自己的工具

```javascript
// 在你的 Node.js 应用中
const fs = require('fs');
const OpenAI = require('openai');

const djangoExpertPrompt = fs.readFileSync(
  'extracted_prompts/django-backend-expert_prompt.txt',
  'utf-8'
);

const openai = new OpenAI();

async function djangoAssistant(userQuery) {
  const completion = await openai.chat.completions.create({
    model: "gpt-4o",
    messages: [
      { role: "system", content: djangoExpertPrompt },
      { role: "user", content: userQuery }
    ]
  });

  return completion.choices[0].message.content;
}

// 使用
const code = await djangoAssistant("Create a user model with email auth");
console.log(code);
```

---

## ⚙️ 需要适配的部分

### ✅ 完全通用（无需修改）

- 核心专业知识和指导
- 架构模式和最佳实践
- 代码示例和模式
- 思维方式和方法论

### ⚠️ 可能需要调整

1. **工具调用引用**
   ```
   原始: "Use WebFetch to get documentation"
   适配: 根据目标平台的能力调整
   ```

2. **Claude 特定语法**
   ```
   原始: "@agent-code-reviewer"
   适配: 直接说 "Review the code with security focus"
   ```

3. **返回格式**
   ```
   原始: "Return structured findings for main agent coordination"
   适配: 保留格式但无需提及"agent coordination"
   ```

### 🔧 简单的适配脚本

```python
def adapt_for_platform(prompt, platform='openai'):
    """适配提示词到特定平台"""

    # 移除 Claude Code 特定引用
    prompt = prompt.replace('@agent-', '')
    prompt = prompt.replace('main agent coordination', 'structured output')

    # 根据平台调整工具引用
    if platform == 'openai':
        prompt = prompt.replace('Use WebFetch', 'Search the web if needed')
    elif platform == 'gemini':
        prompt = prompt.replace('Use context7 MCP', 'Reference latest documentation')

    return prompt

# 使用
original_prompt = Path('extracted_prompts/code-reviewer_prompt.txt').read_text()
adapted_prompt = adapt_for_platform(original_prompt, 'openai')
```

---

## 📊 兼容性矩阵

| 特性 | GPT-4 | Gemini | Claude API | Copilot | Ollama |
|------|-------|--------|------------|---------|--------|
| 系统提示词 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 长上下文 | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |
| 代码生成 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 结构化输出 | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| 工具调用 | ✅ | ✅ | ✅ | ❌ | ❌ |
| 文件操作 | ❌ | ❌ | ❌ | ✅* | ❌ |

*通过 IDE 集成

---

## 🎓 最佳实践

### 1. 选择合适的提示词

```
简单任务: 使用单个专家提示词
复杂任务: 组合多个专家（手动协调）
```

### 2. 组合使用示例

```python
# 完整的开发工作流
step1_prompt = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()
step2_prompt = Path('extracted_prompts/code-reviewer_prompt.txt').read_text()
step3_prompt = Path('extracted_prompts/performance-optimizer_prompt.txt').read_text()

# 第 1 步：开发
code = gpt4(system=step1_prompt, user="Build auth system")

# 第 2 步：审查
review = gpt4(system=step2_prompt, user=f"Review this code:\n{code}")

# 第 3 步：优化
optimized = gpt4(system=step3_prompt, user=f"Optimize:\n{code}")
```

### 3. 创建提示词库

```
my_prompts/
├── backend/
│   ├── django_expert.txt
│   ├── laravel_expert.txt
│   └── rails_expert.txt
├── frontend/
│   ├── react_expert.txt
│   └── vue_expert.txt
└── core/
    ├── code_reviewer.txt
    └── performance_optimizer.txt
```

---

## 🚀 高级技巧

### 技巧 1: 动态提示词选择

```python
def select_expert(file_extension):
    """根据文件类型自动选择专家"""
    experts = {
        '.py': 'python-expert',
        '.js': 'react-component-architect',
        '.tsx': 'react-component-architect',
        '.php': 'laravel-backend-expert',
        '.rb': 'rails-backend-expert'
    }

    expert = experts.get(file_extension, 'backend-developer')
    return Path(f'extracted_prompts/{expert}_prompt.txt').read_text()
```

### 技巧 2: 提示词链

```python
def chain_experts(user_query):
    """模拟 Claude Code 的多智能体协作"""

    # 1. 技术负责人分析
    lead_prompt = Path('extracted_prompts/tech-lead-orchestrator_prompt.txt').read_text()
    plan = llm(system=lead_prompt, user=user_query)

    # 2. 根据计划选择专家
    if 'django' in plan.lower():
        expert_prompt = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()
        code = llm(system=expert_prompt, user=user_query)

    # 3. 代码审查
    review_prompt = Path('extracted_prompts/code-reviewer_prompt.txt').read_text()
    review = llm(system=review_prompt, user=f"Review:\n{code}")

    return {'code': code, 'review': review}
```

### 技巧 3: 与 LangChain 集成

```python
from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# 加载专家
django_expert = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()

# 创建专业化的 LLM
llm = ChatOpenAI(model='gpt-4o', temperature=0.7)

messages = [
    SystemMessage(content=django_expert),
    HumanMessage(content="Build a REST API for blog posts")
]

response = llm(messages)
```

---

## 📝 总结

### ✅ 你可以这样做：

1. **提取所有提示词**到纯文本文件
2. **在任何 LLM 中使用**（GPT-4, Gemini, Claude API, etc.）
3. **创建自定义 GPTs / Assistants**
4. **集成到自己的应用**中
5. **在 IDE 中使用**（Cursor, VS Code Copilot）
6. **本地模型运行**（Ollama, LM Studio）

### ⚠️ 注意事项：

1. 某些 Claude Code 特定引用需要轻微调整
2. 工具调用功能取决于目标平台
3. 不会有自动的多智能体协作（需手动协调）

### 🎯 核心价值：

**33 个高质量、久经测试的专家级提示词模板**，免费使用于任何项目和平台！

---

**许可证**: MIT - 可自由使用、修改、分发

**原项目**: https://github.com/vijaythecoder/awesome-claude-agents
