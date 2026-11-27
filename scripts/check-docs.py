"""Check relative Markdown links and XML well-formedness using only Python stdlib."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
count = 0
for page in [root / 'README.md', *sorted((root / 'docs').glob('*.md'))]:
    for target in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')):
        if '://' in target or target.startswith('#'):
            continue
        path = (page.parent / target.split('#')[0]).resolve()
        if not path.exists():
            raise AssertionError(f'{page.name}: broken link {target}')
        count += 1
for xml in (root / 'app/src/main').rglob('*.xml'):
    ET.parse(xml)
default = ET.parse(root / 'app/src/main/res/values/strings.xml').getroot()
chinese = ET.parse(root / 'app/src/main/res/values-zh/strings.xml').getroot()
assert {e.attrib['name'] for e in default} == {e.attrib['name'] for e in chinese}
print(f'PASS: {count} relative documentation links, XML parsing and translation key parity')
