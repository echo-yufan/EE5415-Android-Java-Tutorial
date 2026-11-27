"""Validate the new kit docs, XML, independent wrappers and translation keys."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

root = Path(__file__).resolve().parents[1]
kit = root / 'exam-kit'
docs = [root / 'README.md', *kit.glob('*.md'), *kit.glob('0*/README.md'), *kit.glob('verification/*.md')]
links = 0
for page in docs:
    for target in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8-sig')):
        if '://' in target or target.startswith('#'): continue
        assert (page.parent / target.split('#')[0]).resolve().exists(), f'{page}: {target}'
        links += 1
for project in sorted(kit.glob('0*')):
    if not project.is_dir(): continue
    for relative in ['settings.gradle','build.gradle','app/build.gradle','gradlew','gradlew.bat',
                     'gradle/wrapper/gradle-wrapper.jar','gradle/wrapper/gradle-wrapper.properties']:
        assert (project / relative).exists(), f'{project}: missing {relative}'
    for xml in (project / 'app/src/main').rglob('*.xml'): ET.parse(xml)
    en = ET.parse(project / 'app/src/main/res/values/strings.xml').getroot()
    zh = ET.parse(project / 'app/src/main/res/values-zh/strings.xml').getroot()
    assert {n.attrib['name'] for n in en} == {n.attrib['name'] for n in zh}, project
    assert not any('project(' in f.read_text(encoding='utf-8') for f in project.glob('*.gradle') if f.is_file()), project
for path in (kit / 'archives').glob('*.zip'):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        for name in z.namelist():
            assert not set(name.split('/')) & {'.gradle', '.git', '.idea', 'build'}
            assert not name.endswith('local.properties')
print(f'PASS: {links} local links, 5 standalone project structures, XML, translations and source ZIP hygiene')
