"""Install/test all five ready projects on an existing test emulator.

Only the five com.example.examkit.* test apps have their data cleared.
Rotation preferences are restored in finally. No other app data is touched.
"""
from pathlib import Path
import argparse
import json
import re
import subprocess
import time
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--adb', required=True)
parser.add_argument('--serial', required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
out = root / 'exam-kit/verification/local'
out.mkdir(parents=True, exist_ok=True)
results = []

def adb(*parts):
    return subprocess.check_output([args.adb, '-s', args.serial, *parts], timeout=45)

def shell(*parts):
    return adb('shell', *parts).decode('utf-8', errors='replace').strip()

def snapshot():
    shell('uiautomator', 'dump', '/data/local/tmp/ee5415-kit.xml')
    return ET.fromstring(shell('cat', '/data/local/tmp/ee5415-kit.xml'))

def find(tree, name):
    return next((n for n in tree.iter('node') if n.attrib.get('resource-id', '').endswith(':id/' + name)), None)

def tap(tree, name):
    n = find(tree, name)
    assert n is not None, 'Missing visible control: ' + name
    x1, y1, x2, y2 = map(int, re.findall(r'\d+', n.attrib['bounds']))
    shell('input', 'tap', str((x1+x2)//2), str((y1+y2)//2))
    time.sleep(.35)

def check(condition, project, label):
    assert condition, project + ': ' + label
    results.append({'project': project, 'check': label, 'status': 'PASS'})
    print('PASS:', project, label, flush=True)

def screenshot(name):
    (out / (name + '.png')).write_bytes(adb('exec-out', 'screencap', '-p'))

specs = [
    ('00-starter', 'starter', 2, '20.00'),
    ('01-bmi', 'bmi', 3, '22.86'),
    ('02-temperature', 'temperature', 1, '32.00'),
    ('03-grade', 'grade', 2, '74.00'),
    ('04-tip-split', 'tipsplit', 3, '55.00')
]
auto = shell('settings', 'get', 'system', 'accelerometer_rotation')
rotation = shell('settings', 'get', 'system', 'user_rotation')
try:
    shell('settings', 'put', 'system', 'accelerometer_rotation', '0')
    shell('settings', 'put', 'system', 'user_rotation', '0')
    for folder, appid, count, expected in specs:
        package = 'com.example.examkit.' + appid
        apk = root / 'exam-kit' / folder / 'app/build/outputs/apk/debug/app-debug.apk'
        print(adb('install', '-r', str(apk)).decode().strip(), flush=True)
        shell('pm', 'clear', package)
        shell('am', 'start', '-n', package + '/com.example.examkit.MainActivity')
        time.sleep(.8)
        main = snapshot()
        actual_count = sum(find(main, 'input'+str(i)) is not None for i in (1,2,3))
        check(actual_count == count, folder, 'correct visible input count')
        tap(main, 'exampleButton')
        main = snapshot()
        check(bool(find(main, 'input1').attrib.get('text')), folder, 'example button populates input')
        screenshot(folder + '-input')
        tap(main, 'calculateButton')
        report = snapshot()
        value = find(report, 'resultValue')
        check(value is not None and expected in value.attrib['text'].replace(',', '.'), folder, 'example output ' + expected)
        screenshot(folder + '-result')
        if folder in ('00-starter', '01-bmi'):
            shell('settings', 'put', 'system', 'user_rotation', '1')
            time.sleep(.6)
            landscape = snapshot()
            value = find(landscape, 'resultValue')
            check(value is not None and expected in value.attrib['text'].replace(',', '.'), folder, 'result survives rotation')
            screenshot(folder + '-landscape')
            shell('settings', 'put', 'system', 'user_rotation', '0')
            time.sleep(.6)
        shell('input', 'keyevent', 'KEYCODE_BACK')
        main = snapshot()
        check(find(main, 'input1') is not None and bool(find(main, 'input1').attrib.get('text')), folder, 'back returns to original populated form')
        if folder == '01-bmi':
            shell('am', 'force-stop', package)
            shell('am', 'start', '-n', package + '/com.example.examkit.MainActivity')
            main = snapshot()
            check(find(main, 'input1').attrib.get('text') == '175' and find(main, 'input2').attrib.get('text') == '',
                  folder, 'cold start remembers height and does not remember weight')
        tap(main, 'clearButton')
        main = snapshot()
        check(find(main, 'input1').attrib.get('text') == '', folder, 'clear empties input')
        tap(main, 'calculateButton')
        check(find(snapshot(), 'resultValue') is None, folder, 'empty submit does not open report')
        shell('am', 'force-stop', package)
finally:
    for name, value in [('accelerometer_rotation', auto), ('user_rotation', rotation)]:
        if value == 'null': shell('settings', 'delete', 'system', name)
        else: shell('settings', 'put', 'system', name, value)
    (out / 'device-results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'PASS: {len(results)} device checks across 5 apps', flush=True)
