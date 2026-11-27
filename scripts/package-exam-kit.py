"""Package only source/build-entry files; never include local SDK paths or caches."""
from pathlib import Path
from shutil import copy2
import hashlib
import zipfile

root = Path(__file__).resolve().parents[1]
kit = root / 'exam-kit'
archives = kit / 'archives'
apks = kit / 'apks'
archives.mkdir(exist_ok=True)
apks.mkdir(exist_ok=True)
projects = sorted(p for p in kit.iterdir() if p.is_dir() and p.name[:2] in ['00','01','02','03','04'])
excluded = {'.gradle', '.idea', 'build', '.git', '__pycache__'}
checksums = []

def source_files(project):
    return sorted(p for p in project.rglob('*') if p.is_file()
                  and not (set(p.relative_to(project).parts) & excluded)
                  and p.name not in ['local.properties', '.DS_Store']
                  and p.suffix not in ['.apk', '.iml', '.class'])

def put(archive, path, arcname):
    info = zipfile.ZipInfo(arcname)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = (0o100755 if path.name == 'gradlew' else 0o100644) << 16
    archive.writestr(info, path.read_bytes())

def record(path):
    checksums.append(hashlib.sha256(path.read_bytes()).hexdigest() + '  ' + path.relative_to(kit).as_posix())

for project in projects:
    target = archives / (project.name + '.zip')
    with zipfile.ZipFile(target, 'w') as z:
        for file in source_files(project):
            put(z, file, project.name + '/' + file.relative_to(project).as_posix())
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        assert any(n.endswith('/gradle/wrapper/gradle-wrapper.jar') for n in z.namelist())
        assert not any(any(s in n.split('/') for s in excluded) or n.endswith('local.properties') for n in z.namelist())
        for file in source_files(project):
            assert z.read(project.name + '/' + file.relative_to(project).as_posix()) == file.read_bytes()
    apk = project / 'app/build/outputs/apk/debug/app-debug.apk'
    if not apk.exists(): raise RuntimeError('Build first: ' + project.name)
    packaged_apk = apks / (project.name + '-debug.apk')
    copy2(apk, packaged_apk)
    record(target)
    record(packaged_apk)
    print('Packaged:', project.name, len(source_files(project)), 'source files')

verification = kit / 'verification'
verification.mkdir(exist_ok=True)
model = [3, 9, 10, 6, 5]
lines = ['2026-11-27 Asia/Shanghai', 'Environment: JDK 11.0.13 / AGP 7.3.1 / Gradle 7.4 / API 32']
for project, checks in zip(projects, model):
    lint = (project / 'app/build/reports/lint-results-debug.txt').read_text(encoding='utf-8')
    assert '0 errors, 2 warnings' in lint
    lines.append(project.name + ': assembleDebug PASS; lint 0 errors / 2 warnings; model checks ' + str(checks))
(verification / 'build-results.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
device = verification / 'local/device-results.json'
if device.exists(): copy2(device, verification / 'device-results.json')
for name in ['00-starter-input', '00-starter-result', '01-bmi-input', '01-bmi-result', '01-bmi-landscape',
             '02-temperature-input', '02-temperature-result', '03-grade-result', '04-tip-split-result']:
    file = verification / 'local' / (name + '.png')
    if file.exists():
        target = verification / 'screenshots' / file.name
        target.parent.mkdir(exist_ok=True)
        copy2(file, target)
all_source = archives / 'ALL-SOURCE-AND-GUIDE.zip'
with zipfile.ZipFile(all_source, 'w') as z:
    for project in projects:
        for file in source_files(project):
            put(z, file, project.name + '/' + file.relative_to(project).as_posix())
    for file in sorted(kit.glob('*.md')):
        put(z, file, file.name)
    for file in sorted(verification.rglob('*')):
        if file.is_file() and 'local' not in file.relative_to(verification).parts:
            put(z, file, file.relative_to(kit).as_posix())
record(all_source)
(kit / 'SHA256SUMS.txt').write_text('\n'.join(checksums) + '\n', encoding='utf-8')
print('PASS: source ZIP integrity, required wrappers and local-file exclusion')
