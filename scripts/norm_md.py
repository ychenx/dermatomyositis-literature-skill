import re
import subprocess
import os

def fix_and_convert(input_file, output_html):
    # 1. 读取原始乱码/不规范的 Markdown
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 2. 核心修复逻辑：使用正则在特征字符前强行补齐空行
    # 匹配标题 (#), 表格起始 (|), 分割线 (---), 列表 (* 或 -)
    # 如果这些字符前只有一个换行符，则补成两个
    fixed_content = re.sub(r'([^\n])\n(#)', r'\1\n\n\2', content)        # 修复标题
    fixed_content = re.sub(r'([^\n])\n(\|)', r'\1\n\n\2', fixed_content) # 修复表格
    fixed_content = re.sub(r'([^\n])\n(---)', r'\1\n\n\2', fixed_content) # 修复分割线
    fixed_content = re.sub(r'([^\n])\n([\*\-\+] )', r'\1\n\n\2', fixed_content) # 修复列表

    # 3. 将修复后的内容存为临时文件
    temp_md = "temp_fixed.md"
    with open(temp_md, 'w', encoding='utf-8') as f:
        f.write(fixed_content)

    # 4. 调用 Pandoc 执行转换
    # -f gfm: 指定输入为 GitHub 格式，对表格支持最好
    # -s: 生成完整的 HTML (包含 <head> 和 <body>)
    # --self-contained: 将 CSS 等直接嵌入 HTML，方便单文件传输
    try:
        subprocess.run([
            'pandoc', temp_md, 
            '-f', 'gfm', 
            '-t', 'html', 
            '-s', 
            '--metadata', 'title=文献分析报告',
            '-o', output_html
        ], check=True)
        print(f"成功！报告已生成: {output_html}")
    except FileNotFoundError:
        print("错误：未找到 pandoc，请先安装 pandoc (brew install pandoc 或 choco install pandoc)")
    finally:
        # 清理临时文件
        if os.path.exists(temp_md):
            os.remove(temp_md)

if __name__ == "__main__":
    # 使用你上传的文件名
    fix_and_convert('literature_report_2026-03-18.md', 'report_fixed.html')