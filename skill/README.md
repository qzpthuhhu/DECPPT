# DECPPT - 东方电气专业演示文稿生成助手

<div align="center">

![DECPPT](assets/logo.png)

**基于东方电气品牌视觉识别系统的专业 PPT 生成工具**

[![GitHub stars](https://img.shields.io/github/stars/dec-team/decppt?style=for-the-badge)](https://github.com/dec-team/decppt)
[![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)

</div>

---

## 这是什么？

DECPPT 是一个 **Claude Code Skill**，专门用于生成符合东方电气品牌规范的演示文稿。

### 核心特性

| 特性 | 说明 |
|------|------|
| **品牌一致性** | 严格遵循东方电气潘通蓝色系配色 |
| **企业级规范** | 符合东方电气 VI 视觉识别系统 |
| **5 步流程** | 需求调研 → 内容规划 → 设计决策 → 逐页生成 → 后处理 |
| **模板驱动** | 基于东方电气官方演示文稿模板 |
| **多场景支持** | 工作汇报、项目立项、技术方案、培训材料 |

---

## 快速开始

```bash
# 在 Claude Code 中调用
/skill decppt

# 或者描述需求
"帮我做一个关于 XX 项目的立项汇报 PPT"
```

---

## 品牌色彩

```
主色-深蓝    #003990  - 标题、强调
主色-亮蓝    #008CD6  - 副标题、图表
浅蓝1       #5EB7E8  - 装饰、渐变
浅蓝2       #9FD9F6  - 高亮区域
深灰        #898989  - 正文、次要
浅灰        #BFBFBF  - 边框、分割
```

---

## 工作流程

```
Step 1: 需求调研
   ↓ 了解演示场景、受众、时长
Step 2: 内容规划
   ↓ 生成结构化大纲
Step 3: 设计决策
   ↓ 选择合适的布局和版式
Step 4: 逐页生成
   ↓ 基于东方电气模板生成
Step 5: 后处理
   ↓ 质量检查、导出 PDF
```

---

## 适用场景

- [x] 项目立项汇报
- [x] 工作总结汇报
- [x] 技术方案演示
- [x] 培训课件制作
- [x] 产品介绍展示
- [x] 会议演讲材料

---

## 文件结构

```
DECPPT/
├── SKILL.md           # 核心 Skill 定义
├── README.md          # 本文件
├── assets/
│   └── logo.png       # Logo
├── references/
│   ├── prompts.md     # Prompt 模板
│   ├── layouts.md     # 布局指南
│   └── checklist.md  # 质量检查清单
├── scripts/
│   └── generator.py   # 生成脚本
└── templates/
    └── 东方电气模版.potx  # 官方模板
```

---

## 使用示例

### 基本使用

```
你：帮我做一个关于"智能制造"项目的立项汇报 PPT
Agent：好的，我来帮你制作。请告诉我：
  1. 演示场景？
  2. 核心受众？
  3. 演示时长？
  4. 有没有参考材料？
  5. 有没有特殊要求？
```

### 指定风格

```
你：用东方电气模板做一个技术方案汇报
Agent：好的，将使用东方电气品牌模板为你生成。
```

---

## 质量保证

- [ ] 标题 36-44pt Bold
- [ ] 正文 14-16pt Regular
- [ ] 页边距 ≥0.5"
- [ ] 配色符合品牌规范
- [ ] 字体统一使用微软雅黑
- [ ] 无错别字
- [ ] 图片清晰度 ≥1280px

---

## 依赖

- Python 3.8+
- python-pptx
- lxml
- Pillow
- LibreOffice（PDF 导出）

---

## License

MIT License
