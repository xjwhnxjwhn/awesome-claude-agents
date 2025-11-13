#!/usr/bin/env python3
"""
实际使用示例：在不同 LLM 中使用提取的提示词
Real-world examples of using extracted prompts with different LLMs
"""

from pathlib import Path

# ============================================
# 示例 1: OpenAI GPT-4
# ============================================

def example_openai_gpt4():
    """使用 Django 专家提示词与 GPT-4"""
    print("=" * 60)
    print("示例 1: OpenAI GPT-4 + Django Backend Expert")
    print("=" * 60)

    # 读取提示词
    prompt_path = Path('extracted_prompts/django-backend-expert_prompt.txt')
    if not prompt_path.exists():
        print("请先运行 extract_prompts.py 提取提示词！")
        return

    django_expert_prompt = prompt_path.read_text()

    # OpenAI API 调用代码
    prompt_preview = django_expert_prompt[:200] + "...[完整提示词]..."
    api_code = f'''
import openai

client = openai.OpenAI(api_key='YOUR_API_KEY')

# 读取 Django 专家提示词
django_expert_prompt = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {{
            "role": "system",
            "content": django_expert_prompt  # ← 完整的专家提示词
        }},
        {{
            "role": "user",
            "content": "Build a Django REST API for a blog with posts, comments, and user authentication"
        }}
    ],
    temperature=0.7,
    max_tokens=4000
)

print(response.choices[0].message.content)

# 提示词预览: {prompt_preview}
'''

    print("\n📝 代码示例：")
    print(api_code)
    print("\n✅ GPT-4 现在将表现得像一个 Django 后端专家！")


# ============================================
# 示例 2: Google Gemini
# ============================================

def example_google_gemini():
    """使用 React 专家提示词与 Gemini"""
    print("\n" + "=" * 60)
    print("示例 2: Google Gemini + React Component Architect")
    print("=" * 60)

    prompt_path = Path('extracted_prompts/react-component-architect_prompt.txt')
    if not prompt_path.exists():
        print("请先运行 extract_prompts.py 提取提示词！")
        return

    react_expert_prompt = prompt_path.read_text()
    prompt_preview = react_expert_prompt[:200] + "...[完整提示词]..."

    api_code = f'''
import google.generativeai as genai

# 读取 React 专家提示词
react_expert_prompt = Path('extracted_prompts/react-component-architect_prompt.txt').read_text()

genai.configure(api_key='YOUR_API_KEY')

model = genai.GenerativeModel(
    model_name='gemini-1.5-pro',
    system_instruction=react_expert_prompt  # ← 完整的专家提示词
)

response = model.generate_content(
    "Create a reusable data table component with sorting, filtering, and pagination"
)

print(response.text)

# 提示词预览: {prompt_preview}
'''

    print("\n📝 代码示例：")
    print(api_code)
    print("\n✅ Gemini 现在是 React 组件架构专家！")


# ============================================
# 示例 3: 模拟多智能体工作流
# ============================================

def example_multi_agent_workflow():
    """模拟 Claude Code 的多智能体协作"""
    print("\n" + "=" * 60)
    print("示例 3: 多智能体工作流模拟（手动协调）")
    print("=" * 60)

    workflow_code = '''
from pathlib import Path

# 加载多个专家
tech_lead_prompt = Path('extracted_prompts/tech-lead-orchestrator_prompt.txt').read_text()
django_expert_prompt = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()
code_reviewer_prompt = Path('extracted_prompts/code-reviewer_prompt.txt').read_text()

# 第 1 步：技术负责人分析任务
def step1_analyze(user_request):
    response = openai.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": tech_lead_prompt},
            {"role": "user", "content": user_request}
        ]
    )
    return response.choices[0].message.content

# 第 2 步：Django 专家实现
def step2_implement(analysis, user_request):
    response = openai.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": django_expert_prompt},
            {"role": "user", "content": f"根据分析：\\n{analysis}\\n\\n实现：{user_request}"}
        ]
    )
    return response.choices[0].message.content

# 第 3 步：代码审查
def step3_review(code):
    response = openai.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": code_reviewer_prompt},
            {"role": "user", "content": f"审查以下代码：\\n\\n{code}"}
        ]
    )
    return response.choices[0].message.content

# 执行完整工作流
user_request = "构建一个用户认证系统"
analysis = step1_analyze(user_request)
code = step2_implement(analysis, user_request)
review = step3_review(code)

print("分析:", analysis)
print("\\n代码:", code)
print("\\n审查:", review)
'''

    print("\n📝 完整工作流代码：")
    print(workflow_code)
    print("\n✅ 手动协调多个专家，模拟 Claude Code 的协作流程！")


# ============================================
# 示例 4: ChatGPT Custom GPT 配置
# ============================================

def example_custom_gpt():
    """为 ChatGPT Custom GPT 准备配置"""
    print("\n" + "=" * 60)
    print("示例 4: ChatGPT Custom GPT 配置")
    print("=" * 60)

    instructions = '''
📝 在 ChatGPT 中创建 Custom GPT 的步骤：

1. 访问 https://chat.openai.com/gpts/editor
2. 点击 "Create a GPT"
3. 填写以下信息：

   Name: Django Backend Expert
   Description: 专业的 Django 后端开发专家，精通 Django ORM、REST API、性能优化等

4. 在 "Instructions" 中粘贴：
   extracted_prompts/django-backend-expert_prompt.txt 的完整内容

5. （可选）上传相关文档作为 Knowledge

6. 保存并使用！

现在你有了一个专业的 Django 开发助手 GPT！

类似的，你可以为每个专家创建独立的 Custom GPT：
- React Component Architect GPT
- Code Reviewer GPT
- Performance Optimizer GPT
- Laravel Backend Expert GPT
... 等等
'''

    print(instructions)


# ============================================
# 示例 5: Cursor / VS Code 集成
# ============================================

def example_cursor_vscode():
    """在 Cursor 或 VS Code 中使用"""
    print("\n" + "=" * 60)
    print("示例 5: Cursor / VS Code 集成")
    print("=" * 60)

    instructions = '''
📝 方法 1: .cursorrules 文件（Cursor）

1. 在项目根目录创建 .cursorrules 文件
2. 粘贴你选择的专家提示词：

   cat extracted_prompts/django-backend-expert_prompt.txt > .cursorrules

3. 现在 Cursor 在这个项目中将自动表现为 Django 专家！


📝 方法 2: VS Code Copilot Instructions

1. 创建 .github/copilot-instructions.md
2. 内容格式：

   # AI Assistant Instructions

   ## Role
   [粘贴专家提示词的第一段]

   ## Guidelines
   [粘贴核心指导内容]

3. GitHub Copilot 将遵循这些指令


📝 方法 3: 直接在 Chat 中使用

1. 打开 Cursor/VS Code Chat
2. 输入：
   "请扮演以下角色：[粘贴提示词前 500 字]"
3. 然后正常对话开发
'''

    print(instructions)


# ============================================
# 示例 6: 本地模型（Ollama）
# ============================================

def example_ollama_local():
    """使用本地 LLM 模型"""
    print("\n" + "=" * 60)
    print("示例 6: 本地模型（Ollama）")
    print("=" * 60)

    code = '''
import ollama
from pathlib import Path

# 读取 Python 专家提示词
python_expert_prompt = Path('extracted_prompts/python-expert_prompt.txt').read_text()

# 使用本地 Llama 模型
response = ollama.chat(
    model='llama3.1:70b',  # 或其他模型：qwen2.5:72b, mistral-nemo 等
    messages=[
        {
            'role': 'system',
            'content': python_expert_prompt
        },
        {
            'role': 'user',
            'content': 'Write an async web scraper using httpx and beautifulsoup4'
        }
    ],
    options={
        'temperature': 0.7,
        'num_ctx': 8192  # 上下文长度
    }
)

print(response['message']['content'])

# ✅ 本地运行，完全隐私，无 API 费用！
# 注意：较小的模型可能效果不如 GPT-4/Claude，但仍然很有用
'''

    print("\n📝 代码示例：")
    print(code)


# ============================================
# 示例 7: LangChain 集成
# ============================================

def example_langchain():
    """与 LangChain 框架集成"""
    print("\n" + "=" * 60)
    print("示例 7: LangChain 集成")
    print("=" * 60)

    code = '''
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from langchain.agents import AgentExecutor, create_openai_tools_agent
from pathlib import Path

# 加载专家提示词
django_expert = Path('extracted_prompts/django-backend-expert_prompt.txt').read_text()

# 创建专业化的聊天模型
llm = ChatOpenAI(
    model='gpt-4o',
    temperature=0.7
)

# 简单对话
def simple_chat(user_query):
    messages = [
        SystemMessage(content=django_expert),
        HumanMessage(content=user_query)
    ]
    return llm(messages).content

# 或者创建带工具的 Agent
from langchain.tools import Tool

tools = [
    Tool(
        name="search_docs",
        func=lambda q: "搜索 Django 文档...",
        description="搜索 Django 官方文档"
    )
]

# 现在你有了一个能使用工具的 Django 专家！
result = simple_chat("如何优化 Django ORM 查询？")
print(result)
'''

    print("\n📝 代码示例：")
    print(code)


# ============================================
# 主函数
# ============================================

def main():
    print("\n🚀 跨平台使用 Awesome Claude Agents 提示词")
    print("=" * 60)
    print()

    # 运行所有示例
    example_openai_gpt4()
    example_google_gemini()
    example_multi_agent_workflow()
    example_custom_gpt()
    example_cursor_vscode()
    example_ollama_local()
    example_langchain()

    print("\n" + "=" * 60)
    print("📚 更多详细信息，请查看 PORTABILITY_GUIDE.md")
    print("=" * 60)


if __name__ == '__main__':
    main()
