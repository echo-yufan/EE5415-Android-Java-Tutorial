"""Produce a single searchable Markdown handbook from the chapter files."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
chapters = sorted((root / 'docs').glob('[0-9][0-9]-*.md'))
parts = ['# Android Java 上机教材（合订本）\n\n'
         '从 SDK 安装到可运行 BMI App；可下载到本地用文本编辑器搜索。'
         '分章目录见 [README](../README.md)。源代码以仓库文件为准。\n']
for chapter in chapters:
    parts.append('\n---\n\n' + chapter.read_text(encoding='utf-8'))
parts.append('\n---\n\n# 附录：核心 Java 与 XML 完整源码\n')
files = sorted((root / 'app/src/main').rglob('*.java')) + sorted((root / 'app/src/main').rglob('*.xml'))
for path in files:
    language = 'java' if path.suffix == '.java' else 'xml'
    parts.append(f'\n## {path.relative_to(root).as_posix()}\n\n```{language}\n'
                 + path.read_text(encoding='utf-8').rstrip() + '\n```\n')
output = root / 'docs/COMPLETE-TUTORIAL.md'
output.write_text('\n'.join(parts), encoding='utf-8')
print(f'Generated {output.name}: {output.stat().st_size} bytes, {len(chapters)} chapters + {len(files)} source files')
