#!/usr/bin/env python3
"""
DECPPT Generator Script
东方电气专业演示文稿生成脚本
"""

import os
import sys
import json
import shutil
from pathlib import Path
from datetime import datetime

# 东方电气品牌色
DEC_COLORS = {
    'primary_dark': '#003990',    # 深蓝
    'primary_light': '#008CD6',   # 亮蓝
    'accent1': '#5EB7E8',         # 浅蓝1
    'accent2': '#9FD9F6',         # 浅蓝2
    'text_dark': '#000000',       # 黑色
    'text_gray': '#898989',       # 深灰
    'border_gray': '#BFBFBF',     # 浅灰
    'bg_white': '#FFFFFF',        # 白色
    'bg_light': '#E7E7E7',        # 浅灰背景
}

# 字体配置
DEC_FONTS = {
    'title_cn': '微软雅黑',
    'title_en': 'Arial Black',
    'body_cn': '微软雅黑',
    'body_en': 'Arial',
}

# 字号配置
DEC_FONT_SIZES = {
    'slide_title': 36,     # 幻灯片标题
    'section_title': 24,   # 章节标题
    'sub_title': 18,       # 小节标题
    'body': 14,            # 正文
    'caption': 10,         # 辅助说明
}


class DECPPTGenerator:
    """东方电气 PPT 生成器"""

    def __init__(self, output_dir=None):
        self.script_dir = Path(__file__).parent.parent
        self.template_path = self.script_dir / 'templates' / '东方电气模版.potx'
        self.output_dir = Path(output_dir) if output_dir else Path('decppt-output')
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_cover(self, title, subtitle='', date=None, presenter=''):
        """生成封面"""
        slide_data = {
            'type': 'cover',
            'title': title,
            'subtitle': subtitle,
            'date': date or datetime.now().strftime('%Y年%m月%d日'),
            'presenter': presenter,
            'color': DEC_COLORS['primary_dark'],
        }
        return slide_data

    def generate_toc(self, chapters):
        """生成目录"""
        slide_data = {
            'type': 'toc',
            'title': '目录',
            'chapters': chapters,
        }
        return slide_data

    def generate_section_cover(self, number, title, subtitle=''):
        """生成章节封面"""
        slide_data = {
            'type': 'section',
            'number': number,
            'title': title,
            'subtitle': subtitle,
            'color': DEC_COLORS['primary_dark'],
        }
        return slide_data

    def generate_content(self, title, points, layout='bullets'):
        """生成内容页"""
        slide_data = {
            'type': 'content',
            'title': title,
            'points': points,
            'layout': layout,
        }
        return slide_data

    def generate_chart(self, title, chart_type, data, description=''):
        """生成图表页"""
        slide_data = {
            'type': 'chart',
            'title': title,
            'chart_type': chart_type,
            'data': data,
            'description': description,
            'colors': [DEC_COLORS['primary_dark'], DEC_COLORS['primary_light'],
                      DEC_COLORS['accent1'], DEC_COLORS['accent2']],
        }
        return slide_data

    def generate_image_text(self, title, image_path, text_points):
        """生成图文页"""
        slide_data = {
            'type': 'image_text',
            'title': title,
            'image_path': image_path,
            'points': text_points,
        }
        return slide_data

    def generate_ending(self, title='感谢聆听', contact=''):
        """生成结尾页"""
        slide_data = {
            'type': 'ending',
            'title': title,
            'contact': contact,
            'color': DEC_COLORS['primary_dark'],
        }
        return slide_data

    def export_json(self, slides, filename='outline.json'):
        """导出大纲 JSON"""
        output_path = self.output_dir / filename
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(slides, f, ensure_ascii=False, indent=2)
        print(f"大纲已导出: {output_path}")
        return output_path

    def get_template_path(self):
        """获取模板路径"""
        return str(self.template_path)

    def print_brand_guide(self):
        """打印品牌指南"""
        print("\n" + "="*50)
        print("东方电气品牌设计指南")
        print("="*50)
        print("\n【色彩体系】")
        for name, color in DEC_COLORS.items():
            print(f"  {name}: {color}")
        print("\n【字体规范】")
        for name, font in DEC_FONTS.items():
            print(f"  {name}: {font}")
        print("\n【字号规范】")
        for name, size in DEC_FONT_SIZES.items():
            print(f"  {name}: {size}pt")
        print("\n" + "="*50)


def main():
    """主函数 - 演示用法"""
    generator = DECPPTGenerator()

    # 打印品牌指南
    generator.print_brand_guide()

    # 示例：生成大纲
    outline = [
        generator.generate_cover(
            title='智能制造项目汇报',
            subtitle='离散制造工厂多智能体协同系统',
            presenter='张三',
        ),
        generator.generate_toc([
            '1. 项目背景',
            '2. 核心方案',
            '3. 技术架构',
            '4. 实施计划',
            '5. 总结展望',
        ]),
        generator.generate_section_cover('01', '项目背景'),
        generator.generate_content(
            '行业现状',
            [
                '离散制造业面临多品种、小批量的生产挑战',
                '传统生产模式效率低下，成本居高不下',
                '智能化转型成为行业共识',
            ]
        ),
        generator.generate_section_cover('02', '核心方案'),
        generator.generate_chart(
            '系统架构',
            'architecture',
            {'layers': ['感知层', '决策层', '执行层']},
        ),
        generator.generate_ending(
            title='感谢聆听',
            contact='zhangsan@dec.cn',
        ),
    ]

    # 导出大纲
    generator.export_json(outline)

    print(f"\n模板路径: {generator.get_template_path()}")
    print(f"输出目录: {generator.output_dir}")


if __name__ == '__main__':
    main()
