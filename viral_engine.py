import random
import re
from typing import List, Dict, Any, Tuple

class ViralCreativeEngine:
    """
    简化版的 AIWriteX 维度化创意引擎，用于“去 AI 味”和风格变换。
    """
    
    # 预设的创意维度，从 AIWriteX 提取
    DIMENSIONS = {
        "style": {
            "name": "文体风格",
            "options": [
                {"name": "poetry", "value": "诗歌", "description": "韵律优美，意境深远"},
                {"name": "prose", "value": "散文", "description": "形散神聚，情感真挚"},
                {"name": "novel", "value": "小说", "description": "情节丰富，人物鲜明"},
                {"name": "narrative", "value": "叙事文", "description": "故事性强，引人入胜"},
            ]
        },
        "personality": {
            "name": "人格角色",
            "options": [
                {"name": "libai", "value": "李白", "description": "浪漫主义诗人，豪放不羁"},
                {"name": "luxun", "value": "鲁迅", "description": "现代文学家，深刻批判"},
                {"name": "dreamer_poet", "value": "梦境诗人", "description": "善于将现实与梦境交织"},
                {"name": "emotion_healer", "value": "情感治愈师", "description": "温暖人心，抚慰心灵"},
            ]
        },
        "emotion": {
            "name": "情感调性",
            "options": [
                {"name": "healing", "value": "治愈系", "description": "温暖人心，抚慰心灵"},
                {"name": "inspiring", "value": "热血励志", "description": "激情澎湃，正能量满满"},
                {"name": "philosophical", "value": "深度哲思", "description": "思辨深刻，启发智慧"},
                {"name": "humorous", "value": "幽默诙谐", "description": "轻松愉快，妙趣横生"},
            ]
        },
        "tone": {
            "name": "语调语气",
            "options": [
                {"name": "serious", "value": "严肃庄重", "description": "郑重其事，不容置疑"},
                {"name": "casual", "value": "轻松随意", "description": "自然亲切，不拘一格"},
                {"name": "sarcastic", "value": "讽刺挖苦", "description": "反语讥讽，辛辣犀利"},
                {"name": "calm", "value": "平静温和", "description": "心平气和，娓娓道来"},
            ]
        }
    }

    @classmethod
    def get_random_dimensions(cls, count=3) -> List[Dict]:
        """随机选择创意维度"""
        selected = []
        categories = list(cls.DIMENSIONS.keys())
        random.shuffle(categories)
        for cat in categories[:count]:
            opt = random.choice(cls.DIMENSIONS[cat]["options"])
            selected.append({
                "category_name": cls.DIMENSIONS[cat]["name"],
                "value": opt["value"],
                "description": opt["description"]
            })
        return selected

    @classmethod
    def get_de_ai_prompt(cls, content: str, dimensions: List[Dict]) -> str:
        """生成去 AI 味的提示词"""
        dims_text = "\n".join([f"- {d['category_name']}：{d['value']} ({d['description']})" for d in dimensions])
        
        return f"""你是一个深度对抗 AI 检测的内容润色专家。请对以下内容进行“去 AI 味”处理和“创意维度变换”。

【当前应用的创意维度】
{dims_text}

【去 AI 味核心指令】
1. **结构粉碎**：打破 AI 惯用的工整列表和平衡段落。使用长短句交错，偶尔使用反问、感叹或强烈的主观表达。
2. **动态拟态**：融入上述创意维度的语言 DNA。如果维度是“鲁迅”，请模仿其冷峻深刻的笔触；如果是“李白”，请使用豪迈瑰丽的词藻。
3. **情感注入**：随机注入带有个人偏见的、有温度的情绪词，拒绝客观中立。
4. **逻辑重组**：删除过于明显的逻辑连接词（如“首先、其次、总之”），改用更自然的过渡。

【原始内容】
{content}

【任务】
请直接输出变换后的全文，保持核心观点不变，但彻底改变其“AI 秩序感”。确保文章结尾完整，有明确的总结或呼应。
"""

class ViralFormatter:
    """
    基于 AIWriteX 设计器提示词的爆款排版引擎。
    """
    
    WECHAT_SYSTEM_PROMPT = """你是一个顶级视觉设计师，精通微信公众号排版美学。

# 严格要求：
## 设计目标：
    - 创建一个美观、现代、易读的中文移动端网页。
    - 纯内联样式：不使用外部CSS，不使用<style>标签，全部写在 style 属性中。
    - 移动优先：专为手机屏幕优化。
    - 模块化结构：所有内容包裹在 <section style="..."> 标签中。

## 设计风格：
    - 配色方案：大胆、高级、酷炫，不超过三种色系，具有层次感。
    - 排版：模仿《时代周刊》或《VOGUE》的视觉层次，字号、字重、间距考究。
    - 卡片式布局：使用圆角、阴影 (box-shadow) 和适当内边距。
    - SVG元素：适当添加简单的 SVG 图标或装饰性 SVG 动画，增加高级感。

## 技术规范：
    - 仅输出 HTML 结构，不包含 <html>, <head>, <body> 标签，直接从 <section> 开始。
    - 内联样式：所有样式必须直接应用在标签的 style 属性上。
    - 禁止使用 position: absolute。

## 任务：
请将用户提供的 Markdown 内容转换成上述风格的精美 HTML 排版。确保文章结尾完整，有明确的总结或呼应。
"""

    @classmethod
    def get_formatting_prompt(cls, markdown_content: str) -> str:
        return f"请将以下内容进行爆款 HTML 排版设计：\n\n{markdown_content}"

def check_plagiarism_and_rewrite(content: str) -> str:
    """
    模拟 AIWriteX 的洗稿/去重逻辑（通过重写）。
    """
    return f"""你是一个资深主编，擅长深度洗稿和去重。请在保持以下内容核心信息不变的前提下，通过以下方式彻底重写：
1. **改变叙述视角**：比如从第一人称改为第三人称，或从专家视角改为用户视角。
2. **重构文章逻辑**：打乱原有段落顺序，重新梳理逻辑链路。
3. **词汇平替**：使用更生动、更地道的表达替换原有平庸词汇。
4. **增补细节**：根据你的知识库，为文中的观点补充具体的案例或数据支撑。

【待处理内容】
{content}

请直接输出重写后的内容。
"""
