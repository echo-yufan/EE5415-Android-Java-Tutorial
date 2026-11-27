"""Exercise only this tutorial package on an already-running test emulator.

Usage: python scripts/smoke-device.py --adb PATH --serial emulator-5554
The script clears THIS tutorial app's test data, toggles rotation temporarily,
and writes screenshots/XML under verification/local. Never run on a personal
installation whose tutorial records you want to keep.
"""
import argparse
from pathlib import Path
import re
import subprocess
import time
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--adb', required=True)
parser.add_argument('--serial', required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
out = root / 'verification/local'
out.mkdir(parents=True, exist_ok=True)
package = 'com.example.exam.bmi'
checks = []

def adb(*words):
    return subprocess.check_output([args.adb, '-s', args.serial, *words], timeout=30)

def shell(*words):
    return adb('shell', *words).decode('utf-8', errors='replace').strip()

def dump():
    shell('uiautomator', 'dump', '/data/local/tmp/ee5415-window.xml')
    xml = shell('cat', '/data/local/tmp/ee5415-window.xml')
    return ET.fromstring(xml)

def node(identifier):
    for item in dump().iter('node'):
        if item.attrib.get('resource-id') == f'{package}:id/{identifier}':
            return item
    raise AssertionError(f'No visible node: {identifier}')

def tap(identifier):
    item = node(identifier)
    x1, y1, x2, y2 = map(int, re.findall(r'\d+', item.attrib['bounds']))
    shell('input', 'tap', str((x1 + x2) // 2), str((y1 + y2) // 2))
    time.sleep(.3)

def enter(identifier, text):
    tap(identifier)
    shell('input', 'text', text)

def screen(name):
    (out / f'{name}.png').write_bytes(adb('exec-out', 'screencap', '-p'))
    (out / f'{name}.xml').write_text(ET.tostring(dump(), encoding='unicode'), encoding='utf-8')

def check(condition, label):
    if not condition:
        raise AssertionError(label)
    checks.append(label)
    print('PASS:', label, flush=True)

auto = shell('settings', 'get', 'system', 'accelerometer_rotation')
rotation = shell('settings', 'get', 'system', 'user_rotation')
try:
    shell('settings', 'put', 'system', 'accelerometer_rotation', '0')
    shell('settings', 'put', 'system', 'user_rotation', '0')
    shell('pm', 'clear', package)
    shell('am', 'start', '-n', f'{package}/.MainActivity')
    time.sleep(1)
    tap('historyBtn')
    check(bool(node('historyTV').attrib.get('text')), 'empty history renders')
    tap('historyBackBtn')
    tap('reportBtn')
    check(node('heightET') is not None, 'empty submit stays on input page')
    enter('heightET', '175')
    enter('weightET', '70')
    enter('ageET', '20')
    shell('input', 'keyevent', 'KEYCODE_BACK')  # Dismiss keyboard.
    tap('maleRB')
    screen('01-input')
    tap('reportBtn')
    check('22.86' in node('resultTV').attrib['text'], '175 cm / 70 kg = 22.86')
    screen('02-report')
    shell('settings', 'put', 'system', 'user_rotation', '1')
    time.sleep(1)
    check('22.86' in node('resultTV').attrib['text'], 'report survives landscape recreation')
    screen('03-report-landscape')
    shell('settings', 'put', 'system', 'user_rotation', '0')
    time.sleep(1)
    tap('backBtn')
    check(node('heightET').attrib['text'] == '175', 'finish returns to original inputs')
    tap('reportBtn')
    tap('reportHistoryBtn')
    history = node('historyTV').attrib['text']
    check(history.count('22.86') == 1, 'same-day submissions keep one daily record')
    screen('04-history')
    shell('am', 'force-stop', package)
    shell('am', 'start', '-n', f'{package}/.MainActivity')
    time.sleep(1)
    check(node('heightET').attrib['text'] == '175', 'height preferences survive relaunch')
    check(node('ageET').attrib['text'] == '20', 'age preferences survive relaunch')
    check(node('maleRB').attrib['checked'] == 'true', 'gender preferences survive relaunch')
    check(node('weightET').attrib['text'] != '70', 'weight is not restored after relaunch')
    screen('05-relaunch')
finally:
    for key, value in [('accelerometer_rotation', auto), ('user_rotation', rotation)]:
        if value == 'null':
            shell('settings', 'delete', 'system', key)
        else:
            shell('settings', 'put', 'system', key, value)
    (out / 'smoke-results.txt').write_text('\n'.join(checks) + '\n', encoding='utf-8')
print(f'PASS: {len(checks)} device checks', flush=True)
