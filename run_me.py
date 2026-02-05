import pikepdf
import random
import string


def create_scrambled_cmap(original_cmap_bytes):
    """
    创建一个虚假的 CMap (Character Map)。
    这里我们构建一个看起来合法但实际上映射错乱的 ToUnicode Stream。
    """
    # 定义一个基本的 CMap 头部
    cmap_header = """
/CIDInit /ProcSet findresource begin
12 dict begin
begincmap
/CIDSystemInfo
<< /Registry (Adobe)
/Ordering (UCS)
/Supplement 0
>> def
/CMapName /Adobe-Identity-UCS def
/CMapType 2 def
1 begincodespacerange
<0000> <FFFF>
endcodespacerange
1 beginbfrange
<0000> <FFFF> <0041>
endbfrange
endcmap
CMapName currentfile /CMap defineresource pop
end
end
"""
    # 上面的 <0000> <FFFF> <0041> 意味着把几乎所有字符都强行映射到 'A' (0041)
    # 或者起始位置，导致复制出来全是重复字符或乱码。
    # 如果想更彻底，可以将其映射到私有区域字符。

    return cmap_header.encode('utf-8')


def obfuscate_pdf(input_path, output_path):
    print(f"正在处理文件: {input_path}")

    try:
        # 打开 PDF，allow_overwriting_input 允许覆盖（如果不覆盖原文件可忽略）
        pdf = pikepdf.open(input_path, allow_overwriting_input=True)

        # 统计修改的字体数量
        fonts_modified = 0

        # 遍历所有页面
        for page in pdf.pages:
            # 获取页面资源
            resources = page.get("/Resources")
            if not resources:
                continue

            # 获取字体资源
            fonts = resources.get("/Font")
            if not fonts:
                continue

            # 遍历该页面的所有字体
            for font_name, font_obj in fonts.items():
                # 我们需要找到字体的 ToUnicode 映射表
                # 这个表决定了复制/粘贴时的字符
                if "/ToUnicode" in font_obj:
                    # 方法 A: 直接删除 ToUnicode 表
                    # del font_obj["/ToUnicode"]

                    # 方法 B: 替换为混淆的映射表 (更推荐，因为删除可能导致阅读器尝试自动修复)
                    # 我们写入一个新的流，覆盖原有的映射
                    new_cmap = create_scrambled_cmap(font_obj["/ToUnicode"].read_bytes())
                    font_obj["/ToUnicode"] = pikepdf.Stream(pdf, new_cmap)

                    fonts_modified += 1
                else:
                    # 如果没有 ToUnicode，有些字体可能使用 Encoding
                    # 对于标准字体，强制注入坏的 ToUnicode 也能起到干扰作用
                    pass

        # 另外，为了防止元数据泄露内容，可以清除元数据
        if "/Info" in pdf.trailer:
            del pdf.trailer["/Info"]

        # 保存文件
        pdf.save(output_path)
        print(f"处理完成！已修改 {fonts_modified} 处字体映射。")
        print(f"保存为: {output_path}")
        print("提示：现在文件看起来正常，但复制出来的文字应该是乱码或错误的。")

    except Exception as e:
        print(f"发生错误: {str(e)}")


# 使用示例
if __name__ == "__main__":
    # 请将此处替换为你的文件名
    input_file = r"name.pdf"
    output_file = "protected_example.pdf"

    # 创建一个简单的测试用 PDF (如果不存在)
    import os

    if not os.path.exists(input_file):
        print("未找到输入文件，请确保 pdf 文件存在。")
    else:
        obfuscate_pdf(input_file, output_file)
