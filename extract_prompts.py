#!/usr/bin/env python3
"""
提取 Claude Agents 的通用提示词，用于其他 LLM
Extract universal prompts from Claude Agents for use with other LLMs
"""

import os
import re
from pathlib import Path

def extract_prompt(md_file_path):
    """从 .md 文件中提取纯提示词（去除 YAML frontmatter）"""
    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 移除 YAML frontmatter
    # 匹配 --- ... --- 之间的内容
    prompt = re.sub(r'^---\n.*?\n---\n', '', content, flags=re.DOTALL)

    return prompt.strip()

def extract_agent_name(md_file_path):
    """从文件路径中提取智能体名称"""
    return Path(md_file_path).stem

def convert_to_openai_format(prompt, agent_name):
    """转换为 OpenAI API 格式"""
    return {
        "model": "gpt-4",
        "messages": [
            {
                "role": "system",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "metadata": {
            "agent_name": agent_name,
            "source": "awesome-claude-agents"
        }
    }

def convert_to_gemini_format(prompt, agent_name):
    """转换为 Gemini API 格式"""
    return {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": f"[System Instruction]\n{prompt}\n\n[User Query]\nPlease introduce yourself and your capabilities."}]
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "topP": 0.8,
            "topK": 40
        },
        "metadata": {
            "agent_name": agent_name
        }
    }

def main():
    """主函数：提取所有智能体提示词"""
    agents_dir = Path(__file__).parent / 'agents'
    output_dir = Path(__file__).parent / 'extracted_prompts'
    output_dir.mkdir(exist_ok=True)

    # 遍历所有 .md 文件
    for md_file in agents_dir.rglob('*.md'):
        agent_name = extract_agent_name(md_file)
        prompt = extract_prompt(md_file)

        # 保存纯文本提示词
        txt_file = output_dir / f"{agent_name}_prompt.txt"
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write(prompt)

        print(f"✅ Extracted: {agent_name}")

    print(f"\n📁 所有提示词已保存到: {output_dir}")
    print("\n💡 使用方法:")
    print("   - GPT-4: 将 .txt 内容作为 system message")
    print("   - Gemini: 作为 system instruction 使用")
    print("   - Codex: 作为代码生成的上下文前缀")
    print("   - 任何 LLM: 作为初始系统提示词")

if __name__ == '__main__':
    main()
