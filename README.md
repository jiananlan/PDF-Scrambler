# PDF-Scrambler 📄🚫

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**PDF-Scrambler** 是一个轻量级的 Python 工具，旨在保护 PDF 文档的内容不被轻易复制或通过爬虫提取。

它的核心原理是**语义混淆**：通过修改 PDF 内部的 `ToUnicode` 映射表，使得用户在“复制/粘贴”或“搜索”时得到的是乱码或错误的字符，但完全不影响文档在任何 PDF 阅读器中的**正常阅读和打印效果**。

---

## ✨ 特性

- **不可逆混淆**：打乱字符与 Unicode 的映射关系，让复制出的内容变成“无意义字符”。
- **零视觉损耗**：不改变字体形状、间距或排版，阅读体验始终如一。
- **元数据清理**：可选功能，用于清除 PDF 的作者、标题等敏感元数据。
- **轻量化**：仅依赖 `pikepdf`，处理速度极快。

## 🛠️ 技术原理

PDF 的文字显示逻辑通常分为两层：
1. **显示层 (Glyphs)**：根据字形索引在页面上绘制形状（本项目保持不变）。
2. **语义层 (ToUnicode)**：定义字形索引对应哪个 Unicode 字符（本项目将其打乱）。



## 🚀 快速开始

### 安装依赖
```bash
pip install pikepdf

```

### 使用方法

1. 将你的 PDF 文件放置在项目根目录。
2. 修改 `run_me.py` 中的输入输出文件名。
3. 运行程序：

```bash
python run_me.py

```

## ⚠️ 局限性

* **OCR 防御有限**：由于视觉显示正常，高级 OCR 软件（如 Adobe Acrobat Pro 或 Tesseract）通过图形识别仍能还原文字。
* **搜索功能**：混淆后，PDF 内部的搜索功能（Ctrl+F）将无法正常工作。

## 📜 许可证

本项目采用 [MIT License](https://www.google.com/search?q=LICENSE) 开源。

---

**警告**：本工具仅用于保护个人知识产权，请勿用于违反法律法规或破坏他人合法权益的场景。
