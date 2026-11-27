"""Maintainer tool: produce independent ready-to-open projects from 00-starter.

Students open the generated projects directly; Python is NOT needed to use them.
Re-running overwrites the four derived examples, so keep personal work in a copy.
"""
from pathlib import Path
from shutil import copy2
from xml.sax.saxutils import escape
import re

root = Path(__file__).resolve().parents[1]
kit = root / 'exam-kit'
starter = kit / '00-starter'
source = Path('app/src/main/java/com/example/examkit')

# Common build files: each project owns a complete wrapper, with no parent dependency.
for relative in ['build.gradle', 'gradle.properties', 'gradlew', 'gradlew.bat',
                 'gradle/wrapper/gradle-wrapper.jar', 'gradle/wrapper/gradle-wrapper.properties',
                 '.gitignore', '.gitattributes']:
    target = starter / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    copy2(root / relative, target)
for relative in ['values/styles.xml', 'drawable/ic_ok.xml', 'drawable/ic_notice.xml']:
    target = starter / 'app/src/main/res' / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    copy2(root / 'app/src/main/res' / relative, target)

specs = [
    dict(folder='00-starter', title='通用框架', appid='starter', config={},
         strings={}, zh={}, formula=None, category=None, example='12 + 8 = 20.00'),
    dict(folder='01-bmi', title='BMI 完整实例', appid='bmi',
         config=dict(INPUT_COUNT='3', ASK_GENDER='true', REMEMBER_INPUTS='true',
                     REMEMBER_SECOND_INPUT='false', MIN_1='50', MAX_1='250', MIN_2='2', MAX_2='500',
                     MIN_3='18', MAX_3='120', INTEGER_3='true', EXAMPLE_1='"175"', EXAMPLE_2='"70"', EXAMPLE_3='"20"'),
         strings=dict(app_name='BMI Ready', form_title='BMI calculator',
                      form_description='Adult example: height, weight, age and gender.',
                      input1_label='Height (cm)', input2_label='Weight (kg)', input3_label='Age (years)',
                      result_format='BMI: %1$.2f', result_note='Adult teaching ranges: <18.5 / <25 / <30 / otherwise. Use the table supplied by your question.'),
         zh=dict(app_name='BMI 即用工程', form_title='BMI 计算器', form_description='成人示例：身高、体重、年龄、性别。',
                 input1_label='身高（cm）', input2_label='体重（kg）', input3_label='年龄（岁）',
                 result_format='BMI：%1$.2f', result_note='成人教学阈值：<18.5 / <25 / <30 / 其余。儿童或其他分类表按题目替换。'),
         formula='if (a <= 0 || b <= 0) throw new IllegalArgumentException("positive inputs required");\n        double heightM = a / 100.0;\n        return b / (heightM * heightM);',
         category='if (result < 18.5) return 0;\n        if (result < 25) return 1;\n        if (result < 30) return 2;\n        return 3;',
         example='175 cm / 70 kg / 20岁 / 男 → BMI 22.86；200/100/20 → 25.00、超重'),
    dict(folder='02-temperature', title='双向温度转换', appid='temperature',
         config=dict(INPUT_COUNT='1', SHOW_CHOICE='true', MIN_1='-1000000', MAX_1='1000000', EXAMPLE_1='"0"'),
         strings=dict(app_name='Temperature Ready', form_title='Temperature converter',
                      form_description='Choose the conversion direction. Negative temperatures are allowed.',
                      input1_label='Temperature (unit follows direction)', result_format='Converted temperature: %1$.2f',
                      result_note='C → F: C × 9/5 + 32; F → C: (F - 32) × 5/9. Unit is determined by the selected direction.'),
         zh=dict(app_name='温度即用工程', form_title='双向温度转换', form_description='选择转换方向，可以输入负温度。',
                 input1_label='温度（单位随转换方向）', result_format='转换后温度：%1$.2f',
                 result_note='摄氏→华氏：C × 9/5 + 32；华氏→摄氏：(F - 32) × 5/9。输出单位由所选方向决定。'),
         formula='if (choice == 0) {\n            if (a < -273.15) throw new IllegalArgumentException("below absolute zero");\n            return a * 9.0 / 5.0 + 32;\n        }\n        if (choice == 1) {\n            if (a < -459.67) throw new IllegalArgumentException("below absolute zero");\n            return (a - 32) * 5.0 / 9.0;\n        }\n        throw new IllegalArgumentException("unknown direction");',
         category='return -1;', example='0°C → 32.00；100°C → 212.00；选第二项后 32°F → 0.00'),
    dict(folder='03-grade', title='成绩与等级', appid='grade',
         config=dict(MIN_1='0', MAX_1='100', MIN_2='0', MAX_2='100', EXAMPLE_1='"80"', EXAMPLE_2='"70"'),
         strings=dict(app_name='Grade Ready', form_title='Grade calculator',
                      form_description='Coursework 40% + exam 60%. Both scores are 0–100.',
                      input1_label='Coursework score (40%)', input2_label='Exam score (60%)',
                      result_format='Final score: %1$.2f', result_note='A ≥80, B ≥70, C ≥60, otherwise D.'),
         zh=dict(app_name='成绩即用工程', form_title='总分与等级', form_description='平时分占 40%，考试分占 60%；两项均为 0–100。',
                 input1_label='平时分（40%）', input2_label='考试分（60%）', result_format='总分：%1$.2f',
                 result_note='A ≥80，B ≥70，C ≥60，其余 D。'),
         formula='return a * 0.4 + b * 0.6;',
         category='if (result >= 80) return 0;\n        if (result >= 70) return 1;\n        if (result >= 60) return 2;\n        return 3;',
         example='平时 80、考试 70 → 总分 74.00、B'),
    dict(folder='04-tip-split', title='小费与均摊', appid='tipsplit',
         config=dict(INPUT_COUNT='3', MIN_1='0', MAX_1='1000000', MIN_2='0', MAX_2='100', MIN_3='1', MAX_3='10000',
                     INTEGER_3='true', EXAMPLE_1='"100"', EXAMPLE_2='"10"', EXAMPLE_3='"2"'),
         strings=dict(app_name='Split Bill Ready', form_title='Tip and bill split',
                      form_description='Enter bill amount, tip percentage and number of people.',
                      input1_label='Bill amount', input2_label='Tip (%)', input3_label='People (whole number)',
                      result_format='Amount per person: %1$.2f', result_note='Per person = bill × (1 + tip / 100) / people. People must be positive.'),
         zh=dict(app_name='均摊即用工程', form_title='小费与账单均摊', form_description='输入账单金额、小费百分比和人数。',
                 input1_label='账单金额', input2_label='小费（%）', input3_label='人数（正整数）',
                 result_format='每人应付：%1$.2f', result_note='每人 = 账单 × (1 + 小费 / 100) / 人数。人数必须为正整数。'),
         formula='if (c <= 0 || c != Math.rint(c)) throw new IllegalArgumentException("invalid people count");\n        return a * (1 + b / 100.0) / c;',
         category='return -1;', example='账单100、小费10%、2人 → 每人55.00'),
]

def replace_strings(text, changes):
    for key, value in changes.items():
        pattern = rf'(<string name="{key}">).*?(</string>)'
        text, count = re.subn(pattern, lambda m: m[1] + escape(value) + m[2], text, flags=re.S)
        assert count == 1, key
    return text

base_files = [p.relative_to(starter) for p in starter.rglob('*') if p.is_file()
              and not set(p.relative_to(starter).parts) & {'.gradle', 'build', '.idea'}
              and p.name not in {'local.properties', 'README.md', 'CHECKPOINTS.md'}]
for spec in specs:
    project = kit / spec['folder']
    project.mkdir(parents=True, exist_ok=True)
    if project != starter:
        for relative in base_files:
            target = project / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            copy2(starter / relative, target)
    (project / 'settings.gradle').write_text('''pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = '%s'
include ':app'
''' % spec['folder'], encoding='utf-8')
    (project / 'app/build.gradle').write_text('''plugins { id 'com.android.application' }
android {
    namespace 'com.example.examkit'
    compileSdk 32
    defaultConfig {
        applicationId 'com.example.examkit.%s'
        minSdk 23
        targetSdk 32
        versionCode 1
        versionName '1.0'
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
}
// Java + XML + platform Activity. No external UI libraries.
''' % spec['appid'], encoding='utf-8')
    config_path = project / source / 'FormConfig.java'
    config = config_path.read_text(encoding='utf-8')
    for key, value in spec['config'].items():
        config, count = re.subn(rf'(public static final \w+ {key} = )[^;]+;',
                                lambda m: m[1] + value + ';', config)
        assert count == 1, key
    config_path.write_text(config, encoding='utf-8')
    calculator_path = project / source / 'Calculator.java'
    calculator = calculator_path.read_text(encoding='utf-8')
    if spec['formula']:
        calculator = calculator.replace('return a + b;', spec['formula'])
        calculator = calculator.replace('// 默认模板：两个数相加。已提供可运行逻辑，没有未完成的 TODO。',
                                        '// 当前题例：' + spec['title'] + '。在这里修改公式。')
    if spec['category']:
        calculator = calculator.replace('return -1;', spec['category'])
    calculator_path.write_text(calculator, encoding='utf-8')
    for locale, changes in [('values', spec['strings']), ('values-zh', spec['zh'])]:
        path = project / 'app/src/main/res' / locale / 'strings.xml'
        text = replace_strings(path.read_text(encoding='utf-8'), changes)
        if spec['appid'] == 'grade':
            text = re.sub(r'<string-array name="category_labels">.*?</string-array>',
                          '<string-array name="category_labels"><item>A</item><item>B</item><item>C</item><item>D</item></string-array>', text, flags=re.S)
        path.write_text(text, encoding='utf-8')
    if spec['appid'] == 'grade':
        # Grade A/B are positive indicators; this is deliberately explicit for editing.
        path = project / source / 'ResultActivity.java'
        text = path.read_text(encoding='utf-8').replace('category == 1 ?', 'category <= 1 ?')
        path.write_text(text, encoding='utf-8')
    (project / 'README.md').write_text(f'''# {spec['title']}：直接打开的完整工程

**打开本目录**，不是 app 子目录，也不是整个仓库。这里有自己的 settings.gradle、Gradle wrapper 和 app 模块。

## 先运行

1. Android Studio → Open → 选这个文件夹。
2. SDK Manager 安装 API 32 平台、Build-Tools 30.0.3、Platform-Tools；Gradle JDK 选 JDK 11。
3. 等 Sync，选 Android API ≥23 的设备 → Run app。
4. 点击“填入示例”→“计算”，预期：**{spec['example']}**。

## 拿到题目后改哪些文件

| 修改 | 文件（相对本目录） |
|---|---|
| 输入个数、范围、整数限制、性别/下拉框显隐、示例值 | `app/src/main/java/com/example/examkit/FormConfig.java` |
| 公式、分类边界 | `app/src/main/java/com/example/examkit/Calculator.java` |
| 标签、单位、结果小数位、分类文字 | `app/src/main/res/values/strings.xml` 和 `values-zh/strings.xml` |
| 控件位置、大小、增减控件 | `app/src/main/res/layout/activity_main.xml` 和 `activity_result.xml` |
| 特殊点击逻辑、传更多数据 | `MainActivity.java` B区、`ResultActivity.java` |
| 新增页面、权限 | `app/src/main/AndroidManifest.xml` |

源码里的【改1】至【改7】是固定修改入口；它们已填好可运行实现，不是待补全的空工程。
完整中文教程与逐文件说明：在仓库新分支打开 [exam-kit/GUIDE.md](https://github.com/echo-yufan/EE5415-Android-Java-Tutorial/blob/exam-ready-java-kit/exam-kit/GUIDE.md)。

## 命令行构建

```powershell
$env:JAVA_HOME = '你自己的JDK11目录'
.\\gradlew.bat assembleDebug
```

APK 在 `app/build/outputs/apk/debug/app-debug.apk`。第一次需下载构建依赖，缓存完整后可加 `--offline`。
SDK 路径不随源码分发，Android Studio 会创建本机 local.properties；不要把别人的绝对路径照抄进去。
''', encoding='utf-8')
    print('Prepared:', spec['folder'])
