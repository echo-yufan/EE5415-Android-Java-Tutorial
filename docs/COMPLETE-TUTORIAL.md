# Android Java 上机教材（合订本）

从 SDK 安装到可运行 BMI App；可下载到本地用文本编辑器搜索。分章目录见 [README](../README.md)。源代码以仓库文件为准。


---

# 考场速查：拿到一道计算类 App 题目以后

[回首页](../README.md)

## 先把题目翻译成 6 件事

| 问题 | BMI 例子 | 应写在哪里 |
|---|---|---|
| 输入哪些数据、单位？ | 身高 cm、体重 kg、年龄、性别 | `activity_main.xml` |
| 哪些输入无效？ | 空、格式错误、范围错误、未选性别 | `MainActivity.openReport()` |
| 计算公式是什么？ | kg / (cm / 100.0)² | `BmiCalculator.calculate()` |
| 分类边界是什么？ | <18.5、<25、<30、其余 | `category()` |
| 如何显示、是否第二页？ | 数值、分类、图片、详情 | `ReportActivity` + XML |
| 额外评分点？ | 菜单、中英文、旋转、存储、历史 | 按题目逐项加 |

## 建议实现顺序

1. 新建 **Empty Views Activity + Java**，先 Run 空项目，确认环境可用。
2. XML 放控件：每个会被 Java 操作的控件设置 `android:id="@+id/xxx"`。
3. `onCreate`：`super` → `setContentView` → `findViewById` → `setOnClickListener`。
4. 点击：读字符串 → 空值 → try/catch 解析 → 范围 → 计算 → 展示。
5. 第二页：Java 类、XML 布局、Manifest 注册三者一起完成。
6. 最后处理图片、菜单、语言、横屏、保存，跑一遍验收表再交。

## 常用代码

```java
EditText input = findViewById(R.id.heightET);
TextView output = findViewById(R.id.resultTV);
String s = input.getText().toString().trim();
if (s.isEmpty()) { input.setError("Required"); return; }
double x;
try { x = Double.parseDouble(s); }
catch (NumberFormatException e) { input.setError("Invalid number"); return; }
if (Double.isNaN(x) || Double.isInfinite(x) || x <= 0) {
    input.setError("Must be finite and positive"); return;
}
// TextView 在当前页面布局中存在时才可以这样展示。
output.setText(String.format(java.util.Locale.getDefault(), "%.2f", x));
```

```java
// 发送：MainActivity 的实例方法里
Intent intent = new Intent(this, ReportActivity.class);
intent.putExtra("result", 22.86);
startActivity(intent);

// 接收：ReportActivity 的 onCreate 内
double result = getIntent().getDoubleExtra("result", Double.NaN);
// key、类型必须一致；接收方还要校验缺失值。
findViewById(R.id.backBtn).setOnClickListener(v -> finish());
```

```xml
<!-- 放在 Manifest 的 application 内 -->
<activity android:name=".ReportActivity" android:exported="false" />
```

常用 import：`android.os.Bundle`、`android.content.Intent`、`android.widget.EditText`、`android.widget.TextView`、`android.widget.Button`、`android.widget.Toast`。Alt+Enter 自动导入；不要导入 `android.R`。

## 最容易丢分的 12 件事

- 身高忘了 cm → m；整数除法把小数截掉：用 `100.0`、`9.0 / 5.0`。
- `setText(23)` 被当作资源 ID：用 `String.valueOf(23)`。
- `EditText.toString()` 不是输入：用 `getText().toString()`。
- `findViewById` 放在 `setContentView` 前，或 ID 属于另一页面。
- 两边 Intent key 或类型不同；`putDouble` 对应 `getDouble`。
- 分支用了多个独立 if，结果被后一个覆盖；区间用 if/else 或提前 return。
- 先四舍五入再分类，24.999 显示 25.00 时分错：分类使用原始数值。
- 没有给新 Activity 注册 Manifest。
- 点击返回又 `startActivity(MainActivity)`，页面越叠越多：一般用 `finish()`。
- 横屏固定高度导致按钮跑出屏幕：用 ScrollView。
- 只在中文资源里定义字符串，默认 `values/` 漏掉，其他语言出错。
- 只截图不测试；至少测空值、正常值、0、边界、返回、旋转。

## 遇到错误先定位阶段

| 阶段 | 首先检查 |
|---|---|
| Sync 失败 | 网络、SDK 路径、Gradle/AGP/JDK 组合 |
| 编译失败 | Build 窗口第一条具体错误、XML、import、ID |
| 安装失败 | 设备 API 与 minSdk、空间、旧签名 |
| 点按钮闪退 | Logcat → `FATAL EXCEPTION` → `Caused by` → 自己的 Java 行号 |
| 结果错误 | 单位、括号、整数除法、阈值、是否重复转换 |

详细排错见 [第 9 章](09-troubleshooting.md)。


---

# 1. 从零安装 Android Studio、SDK、JDK 与设备

[回首页](../README.md) · [下一章](02-project-map.md)

## 1.1 先认识这些名称

| 名称 | 它做什么 | 不要混淆 |
|---|---|---|
| Android Studio | 编辑、运行、调试的 IDE | 不是 Android SDK |
| JDK | 运行 Gradle、编译 Java 的工具 | JDK 版本不等于 Android API |
| Android SDK Platform | `android.jar` 等编译平台 | compileSdk 指向它 |
| Build-Tools | 资源编译、打包等工具 | 版本不必等于系统 API |
| Platform-Tools | `adb`，连接和操作设备 | 不等于 Emulator |
| Emulator + System Image | 模拟器程序 + 模拟器里的 Android 系统 | 装 SDK 平台不会自动装系统镜像 |
| Gradle | 执行构建任务 | wrapper 决定项目使用哪个版本 |
| AGP | Android Gradle Plugin，给 Gradle 增加 Android 构建能力 | 与 Gradle 是两个版本号 |

## 1.2 Windows 安装

1. 到 [Android Studio 官网](https://developer.android.com/studio) 下载 Windows 稳定版；国内可试 [官方中国站](https://developer.android.google.cn/studio)。已有可用考试环境时，先使用它。
2. 运行安装程序，安装 Android Studio；安装向导通常可同时安装模拟器组件。安装目录和项目目录建议使用易识别、空间充足的路径。
3. 第一次启动按向导完成设置。标准设置会下载一组默认 SDK 组件；仍需下一步核对本项目要求的 API。
4. 欢迎页 → More Actions → SDK Manager；进入项目后通常是 Tools → SDK Manager。不同版本位置略有变化，可以搜索设置项 “Android SDK”。
5. 记下 **Android SDK Location**。本机是 `D:\Program\Android\Sdk`，你自己的电脑可以不同。

## 1.3 给本仓库安装哪些 SDK

本仓库为了复现已有 BMI 实验，固定 `compileSdk 32`。在 SDK Manager：

1. **SDK Platforms**：勾选 **Android 12L / API 32** 的 SDK Platform。Android 12 API 31 不能替代它。
2. **SDK Tools**：勾选 Android SDK Platform-Tools。
3. 打开 **Show Package Details**，安装 **Android SDK Build-Tools 30.0.3**（本套 AGP 的默认版本）。
4. 推荐安装 Android SDK Command-line Tools；需要模拟器再安装 Android Emulator。
5. Apply → 阅读并接受许可 → 等待下载完成 → Finish。不要下载过程中关闭。

如果题目给了一个能运行的项目，以它的 `compileSdk` 和构建配置为准。本机也有 API 33/36，但“装了 36”不会让要求 32 的项目自动找到 32。

可选命令行（已经安装 Command-line Tools 后）：

```powershell
& 'D:\Program\Android\Sdk\cmdline-tools\latest\bin\sdkmanager.bat' --sdk_root='D:\Program\Android\Sdk' 'platform-tools' 'platforms;android-32' 'build-tools;30.0.3'
& 'D:\Program\Android\Sdk\cmdline-tools\latest\bin\sdkmanager.bat' --licenses
```

`latest` 目录可能是具体版本号，以本机目录为准。PowerShell 遇到带空格的可执行路径，要用 `& '路径'` 执行。

## 1.4 JDK 和版本组合：先核对，再运行

| 场景 | AGP | Gradle | 运行 Gradle 的 JDK | compileSdk |
|---|---|---|---|---|
| 本仓库/本机旧 BMI 实验 | 7.3.1 | 7.4 | 11 | 32 |
| 另一个可选现代组合 | 8.9.2 | 8.11.1 | 17 | 35 |

官方兼容依据：[AGP 7.3](https://developer.android.com/build/releases/agp-7-3-0-release-notes)、[AGP 8.9](https://developer.android.com/build/releases/agp-8-9-0-release-notes)。现代组合仅作迁移参考，未在本机验证；还需 IDE 支持该 AGP。不要只改其中一个版本号。

IDE：File → Settings → Build, Execution, Deployment → Build Tools → Gradle → **Gradle JDK**。本机旧 Studio 的 JDK 是 `D:\Program\Android\Android Studio\jre`，其 `bin/java.exe -version` 显示 11；新版内置 JBR 可能是其他版本。

终端（仅当前 PowerShell 会话生效）：

```powershell
$env:JAVA_HOME = 'D:\Program\Android\Android Studio\jre'
.\gradlew.bat --version
.\gradlew.bat assembleDebug
```

JDK 要指向含 `bin` 的父目录，不要指向 `java.exe`。IDE 的 Gradle JDK 与终端 JAVA_HOME 可能不同。`sourceCompatibility JavaVersion.VERSION_1_8` 只是本项目 Java 源语法级别，不代表 Gradle 应该用 JDK 8 运行。

**新版 IDE 不接受本项目旧 AGP 时**：在该 IDE 新建一个 Java 的 Views 项目，保留生成的插件、wrapper 和 SDK 配置，再迁入 Java/XML/资源与 Manifest 声明；包名一起改。若使用新项目的 AppCompatActivity，要配套 AppCompat 主题；直接使用本仓库 Activity 则配套平台主题。若 targetSdk 35+，按 [官方边到边布局指南](https://developer.android.com/develop/ui/views/layout/edge-to-edge)处理系统栏和窗口 Insets，不能假设旧布局表现完全相同。

## 1.5 打开本仓库

1. GitHub Code → Download ZIP，解压；不要直接在压缩包里编辑。
2. Android Studio → Open → 选择含 `settings.gradle`、`gradlew.bat`、`app/` 的目录。
3. 如提示项目来源信任，确认是你下载的本仓库；等待 Gradle Sync。
4. 如果提示 SDK location not found，在 IDE 选择本机 SDK；或在根目录新建 `local.properties`：

```properties
sdk.dir=D:/Program/Android/Sdk
```

此文件用自己的路径，不上传。第一次同步会访问 Google Maven、Maven Central 和 Gradle 服务；SDK 下载完成不代表 Gradle 插件也已下载。

## 1.6 模拟器

1. Tools → Device Manager（旧版可能叫 AVD Manager）。Create Device → 选择一个普通手机型号。
2. 选择系统镜像；本例 minSdk 23，设备 API 必须 ≥23。优先选择该 IDE/Emulator 支持的稳定镜像。
3. Intel/AMD Windows 一般选 x86_64 镜像，ARM 电脑按可用架构选择；点击 Download 完成镜像下载。
4. Finish → 点击启动按钮。出现 Android 主屏后，在工具栏设备下拉框选择它 → Run `app`。
5. 如果硬件加速不可用，按当前 Emulator 的提示检查 BIOS 虚拟化和 Windows Hypervisor Platform；也可以直接使用真机完成练习。

## 1.7 真机

1. 手机设置 → 关于手机 → 连续点击版本号启用开发者选项。
2. 开发者选项开启 USB 调试；USB 数据线连接电脑；手机弹窗允许这台电脑调试。
3. Windows 若不识别，检查线材、USB 模式和设备厂商驱动。
4. 工具栏选中手机后 Run。命令检查：`adb devices`；出现 `unauthorized` 时在手机确认授权。

ADB 不在 PATH 时用完整路径：

```powershell
& 'D:\Program\Android\Sdk\platform-tools\adb.exe' devices
```

完成标准：看到输入页，输入 175、70、20，选性别，点击计算，报告显示 22.86。


---

# 2. 新建 Java/XML 项目与文件地图

[上一章](01-setup.md) · [下一章](03-layout.md)

## 2.1 自己从空项目开始

1. New Project → Phone and Tablet → **Empty Views Activity** → Next。
2. Name 填 `BmiPractice`，Package name 可填 `com.example.exam.bmi`，Language 选 **Java**。
3. Minimum SDK 可选 API 23。源码语言是 Java，构建脚本使用 Groovy 或 Kotlin DSL 都可以。
4. 老版本若只有 **Empty Activity**，查看它是否生成 `MainActivity.java` 和 `res/layout/activity_main.xml`；新版同名模板可能生成 Kotlin/Compose，不能只凭名称判断。
5. Finish → 等待同步 → 先运行空项目，确认环境正常再改界面。

如果模板生成 `setContent {}`、`@Composable` 和 `.kt`，那是 Compose 路线。Java/XML 练习应另选 Views 模板。

## 2.2 只需先认识这些文件

```text
项目根目录/
├─ settings.gradle                 模块和仓库来源
├─ build.gradle                    AGP 插件版本
├─ gradle/wrapper/                  Gradle 版本与 wrapper JAR
├─ gradlew / gradlew.bat            构建入口
├─ local.properties                你自己的 SDK 路径（不提交）
└─ app/
   ├─ build.gradle                 SDK、包名、依赖、Java 语法级别
   └─ src/main/
      ├─ AndroidManifest.xml       声明有哪些 Activity、哪个是入口
      ├─ java/com/example/exam/bmi/ Java 代码
      └─ res/
         ├─ layout/                页面结构
         ├─ drawable/              图片、形状、矢量图
         ├─ menu/                  菜单项
         ├─ values/                默认字符串、主题
         └─ values-zh/             中文字符串
```

左侧 **Android** 视图会把目录合并展示；想看磁盘真实结构，切换 **Project** 视图。不要修改 `build/` 下自动生成的文件。

## 2.3 迁移本例要保持的对应关系

- Java 第一行 `package com.example.exam.bmi;` 与项目 namespace 对应。
- `R.layout.activity_main` 来自 `res/layout/activity_main.xml`。
- `R.id.heightET` 来自 XML 的 `@+id/heightET`。
- `R.string.height` 来自 `values/strings.xml` 的 `name="height"`。
- Manifest `.ReportActivity` 必须能定位到实际 Java 类。

若换包名，在 Android Studio 用 Refactor → Rename 或同步修改 Java package、namespace、applicationId 和类路径。`applicationId` 是安装标识，namespace 是生成 R 等类的命名空间，本例把两者设为相同便于学习。

## 2.4 Activity 和主题配套

本例用 `android.app.Activity`，没有第三方 UI 依赖，主题继承 `android:style/Theme.Material.Light`，有原生 ActionBar 用来显示菜单。看完整 [styles.xml](../app/src/main/res/values/styles.xml)。

新建模板经常使用 `AppCompatActivity`，它需要 AppCompat 依赖和 AppCompat 兼容主题。你可以保留模板的整套配置；也可以完全采用本仓库平台 Activity/平台主题。不要只换类名而漏改主题。

## 2.5 从本仓库裁出“只有双页面”的基础版

如果题目只要输入与报告，可去掉历史按钮及对应监听器，去掉 `MainActivity` 中 `BmiDbHelper` 保存调用、`HistoryActivity`、`BmiDbHelper`、历史布局和 Manifest 历史声明。若不要求保存资料，再去掉 SharedPreferences 字段、恢复和 `preferences.edit()`。先保持主链路：布局 → 输入 → 公式 → Intent → 报告。

不要只删除一个 Java 文件却留下引用；这种错误会直接编译失败。教材第 4、5 章解释主链路，第 7 章才讲存储。


---

# 3. XML 界面、输入控件与布局

[上一章](02-project-map.md) · [下一章](04-java-validation.md)

## 3.1 怎样新建和编辑布局

`app/src/main/res` 右键 → New → Android Resource Directory → Resource type 选 layout（没有该目录时才新建）。layout 右键 → New → Layout Resource File → 输入 `activity_main`。打开文件选 Code 或 Split；考试中直接写 XML 通常更容易核对 ID。

布局文件名使用小写和下划线。XML 大小写敏感，属性使用 `android:` 前缀，根节点声明 `xmlns:android="http://schemas.android.com/apk/res/android"`。

## 3.2 最小可理解布局

下面可单独放入一个练习布局；完整 BMI 布局见 [activity_main.xml](../app/src/main/res/layout/activity_main.xml)。

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="24dp">
    <EditText
        android:id="@+id/inputET"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:inputType="numberDecimal"
        android:hint="Enter a number" />
    <Button
        android:id="@+id/calculateBtn"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Calculate" />
    <TextView
        android:id="@+id/outputTV"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:textSize="24sp" />
</LinearLayout>
```

练习片段用直接文字便于看懂；最终项目把它们放到 strings.xml，用 `@string/name` 引用，方便中英文切换。

## 3.3 必会属性

| 属性 | 意义 |
|---|---|
| `layout_width` / `layout_height` | 每个控件都需要 |
| `match_parent` | 尽量填满父容器允许的空间 |
| `wrap_content` | 按内容和最小尺寸决定大小 |
| `orientation="vertical"` | LinearLayout 从上到下排列 |
| `padding` | 控件内部留白 |
| `layout_marginTop` | 控件外部向上的间距 |
| `id="@+id/heightET"` | 创建 ID，Java 用它定位 |
| `text` / `hint` | 已显示文字 / 输入为空的提示 |
| `inputType="numberDecimal"` | 提示键盘输入小数；仍需 Java 校验 |
| `textSize="18sp"` | 字体跟随系统字体缩放 |
| `labelFor="@id/heightET"` | 把文字标签关联到输入框 |

尺寸用 dp，字体用 sp，避免到处写 px。RadioButton 要放在同一个 RadioGroup 中才能互斥；未选时 `getCheckedRadioButtonId()` 为 -1。

## 3.4 为什么外面有 ScrollView

输入项多、横屏或键盘弹出时，垂直空间变少。ScrollView 允许滚动到底部。**ScrollView 只能有一个直接子控件**，因此里面放一个 LinearLayout，再把所有输入和按钮放进它。

本例所有页面使用这一结构，即使没有单独横屏布局，也能滚动访问按钮。“横屏可用”和“有专门横屏设计”是两个要求；如果题目要求后者，见第 6 章。

## 3.5 如果题目要求 ConstraintLayout

可保留新项目自带的 ConstraintLayout 依赖和根容器。每个子控件给足水平、垂直约束，例如：

```xml
<!-- 位于 ConstraintLayout 内，根节点还要声明 xmlns:app -->
<Button
    android:id="@+id/reportBtn"
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    android:text="@string/calculate"
    app:layout_constraintStart_toStartOf="parent"
    app:layout_constraintEnd_toEndOf="parent"
    app:layout_constraintTop_toBottomOf="@id/weightET" />
```

`xmlns:app="http://schemas.android.com/apk/res-auto"`。在 ConstraintLayout 里宽度 0dp 通常表示按约束伸展；在普通 LinearLayout 里不能照搬这个解释。本仓库主工程没有 ConstraintLayout 依赖，不能直接把该片段塞进现有布局运行。

小练习：给 BMI 输入页加一个 `CheckBox`“显示更多信息”，然后在点击计算时读取 `isChecked()`。先让控件和监听器正常，再决定如何影响输出。


---

# 4. Java、监听器、输入校验与计算

[上一章](03-layout.md) · [下一章](05-activities.md)

完整代码：[MainActivity.java](../app/src/main/java/com/example/exam/bmi/MainActivity.java)、[BmiCalculator.java](../app/src/main/java/com/example/exam/bmi/BmiCalculator.java)。

## 4.1 Android 不从 main() 开始

系统创建 Activity 时调用 `onCreate`。此时完成页面初始化：

```java
@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    setContentView(R.layout.activity_main);
    EditText heightET = findViewById(R.id.heightET);
    findViewById(R.id.reportBtn).setOnClickListener(v -> openReport());
}
```

`setContentView` 把 XML 变成实际控件；`findViewById` 才能找到它。`openReport()` 是你自己写的方法。监听器里的代码在用户点击时执行，不是在启动时执行。

lambda `v -> openReport()` 等价于传统写法：

```java
findViewById(R.id.reportBtn).setOnClickListener(new android.view.View.OnClickListener() {
    @Override public void onClick(android.view.View v) {
        openReport();
    }
});
```

匿名内部类中如果需要当前 Activity，用 `MainActivity.this`；lambda 里 `this` 仍指外围 Activity。Java 是大小写敏感的语言。

## 4.2 先拿到文本，不能直接拿数字

```java
String heightText = heightET.getText().toString().trim();
```

`getText()` 返回 Editable，`toString()` 得到字符串，`trim()` 去掉首尾空格。空值不能交给 `Double.parseDouble` 直接解析。

## 4.3 校验必须有顺序

1. 必填项是否为空。
2. 格式能否转成数字：`try/catch NumberFormatException`。
3. 是否有限值：拒绝 NaN、Infinity。
4. 数值是否符合题目范围。
5. 单选是否选择、复选是否满足条件。
6. 全部通过才计算、保存和跳转。

```java
if (heightText.isEmpty()) {
    heightET.setError(getString(R.string.required));
    heightET.requestFocus();
    return;
}
double height;
try {
    height = Double.parseDouble(heightText);
} catch (NumberFormatException e) {
    heightET.setError(getString(R.string.invalid_number));
    return;
}
if (Double.isNaN(height) || Double.isInfinite(height) || height <= 0) {
    heightET.setError(getString(R.string.invalid_number));
    return;
}
```

`return` 很关键：错误时停止本次点击流程，否则仍可能跳转。这个片段只有正数限制；完整工程另加身高 50–250、体重 2–500、年龄 18–120 的演示范围。考试范围要重读题目，不能机械套用。

`inputType="numberDecimal"` 只影响键盘，不能替代校验：粘贴、测试和其他输入方式仍可能产生非法值。本例只接受点号小数，不把 `1,75` 自动当作 1.75。

## 4.4 单选与整数

```java
int age = Integer.parseInt(ageText); // 同样需要 try/catch
int checked = genderGroup.getCheckedRadioButtonId();
if (checked == -1) { /* 提示选择 */ return; }
int genderCode = checked == R.id.maleRB ? 0 : 1;
```

传递稳定代码 0/1，比传递“男”或“Male”这样的显示文字更容易兼容多语言。不要把 RadioButton 显示字符串当作永远不变的数据协议。

## 4.5 公式和分类

```java
double heightM = heightCm / 100.0;
double bmi = weightKg / (heightM * heightM);
if (bmi < 18.5) return 0;
if (bmi < 25.0) return 1;
if (bmi < 30.0) return 2;
return 3;
```

公式应先用纸笔验算：175 cm → 1.75 m；70 / (1.75 × 1.75) = 22.857142…，显示两位小数为 22.86。

分类使用原始 bmi，不用格式化后的字符串。24.999 格式化后可能显示 25.00，但本题的分类仍落在 `<25`，这不是浮点分支错误，而是显示精度和分类精度不同。

为什么独立一个 Calculator：公式不依赖控件，能单独测试，也方便考试换题。Java 类里用 `static`，就能直接 `BmiCalculator.calculate(height, weight)`，不用 `new`。

## 4.6 展示数字

```java
// strings.xml: <string name="bmi_value">BMI: %1$.2f</string>
resultTV.setText(getString(R.string.bmi_value, bmi));
```

`%1$` 表示第一个参数，`.2f` 表示两位小数；`%d` 整数、`%s` 字符串。不带 format 的整数 `setText(20)` 会被视为字符串资源 ID，应改用 `setText(String.valueOf(20))`。

练习：先不看源码，写出“读取两个数字，计算矩形面积”的按钮事件，测空输入、0、2.5 × 4。随后把公式改成 BMI，检查单位转换。


---

# 5. Activity、Intent、Bundle 与报告页

[上一章](04-java-validation.md) · [下一章](06-resources-state.md)

## 5.1 新增页面需要三件事

1. 创建 `ReportActivity.java`，继承与你主题配套的 Activity 类。
2. 创建 `res/layout/activity_report.xml`，在新 Activity 的 onCreate 中 `setContentView`。
3. 在 `AndroidManifest.xml` 的 `<application>` 内注册 Activity。

Android Studio 的 New → Activity → Empty Views Activity 通常会代办这些事；手工创建 Java Class 时则需要自己补齐。完整实例：[ReportActivity.java](../app/src/main/java/com/example/exam/bmi/ReportActivity.java)、[报告布局](../app/src/main/res/layout/activity_report.xml)、[Manifest](../app/src/main/AndroidManifest.xml)。

## 5.2 Intent 是启动请求，Bundle 是一组带名字的数据

在 MainActivity 校验通过后：

```java
Intent intent = new Intent(MainActivity.this, ReportActivity.class);
Bundle data = new Bundle();
data.putDouble(MainActivity.EXTRA_HEIGHT, height);
data.putDouble(MainActivity.EXTRA_WEIGHT, weight);
data.putInt(MainActivity.EXTRA_AGE, age);
data.putInt(MainActivity.EXTRA_GENDER, gender);
intent.putExtras(data);
startActivity(intent);
```

这是显式 Intent，明确指定目标类。`EXTRA_HEIGHT` 等常量只是字符串 key，例如 `"height_cm"`；发送和接收共用常量，避免拼写不一致。也可直接用 `intent.putExtra(key, value)`，不必强制另建 Bundle。

| 发送 | 接收 |
|---|---|
| `putDouble(key, x)` | `getDouble(key)` |
| `putInt(key, n)` | `getInt(key)` |
| `putString(key, s)` | `getString(key)` |
| `putBoolean(key, b)` | `getBoolean(key)` |

原 BMI 作业曾用字符串传参；本教学版传解析后的 double/int。两种都能用，但不能一边发 String、另一边按 double 读取。

## 5.3 接收和缺失数据保护

```java
Bundle data = getIntent().getExtras();
if (data == null || !data.containsKey(MainActivity.EXTRA_HEIGHT)) {
    Toast.makeText(this, R.string.invalid_data, Toast.LENGTH_SHORT).show();
    finish();
    return;
}
double height = data.getDouble(MainActivity.EXTRA_HEIGHT);
```

完整源码还检查其余 key、年龄、性别和公式输入。`getDouble` 缺失时可能给默认 0，不能把“没有异常”当作“数据有效”。本例报告页设为不导出，外部 App 不能随意启动；内部调用仍应保持协议一致。

## 5.4 渲染报告

```java
double bmi = BmiCalculator.calculate(height, weight);
int category = BmiCalculator.category(bmi);
String[] labels = getResources().getStringArray(R.array.categories);
TextView resultTV = findViewById(R.id.resultTV);
resultTV.setText(getString(R.string.bmi_value, bmi));
```

分类输出采用资源数组，顺序必须与 category 的 0/1/2/3 对应。详情格式化使用参数，避免在 Java 中写死语言。图片随分类变化，见第 6 章。

## 5.5 返回使用 finish()

`startActivity` 会把新页面压到返回栈。主页面 → 报告页，点击 `finish()` 关闭报告，回到原来的主页面；它原有输入通常还在。

不要为了“返回”再新建 MainActivity，否则返回栈会变成 Main → Report → Main → Report……。题目要求“重新开始一份表单”时，再单独考虑清空和导航策略。

## 5.6 生命周期与数据的存活时间

常见流转：`onCreate → onStart → onResume`，被遮挡/离开时 `onPause → onStop`，销毁时可能 `onDestroy`。进程被系统直接终止时，不保证一定调用 onDestroy。

| 数据 | 只存在哪里是否足够？ |
|---|---|
| 临时局部变量 | 方法结束就不能靠它保存状态 |
| Activity 字段 | 实例重建后会丢失 |
| 有 ID 的 EditText 等控件 | 通常由系统保存和恢复视图状态 |
| 小型临时业务状态 | `onSaveInstanceState` Bundle |
| 重启 App 仍需保留的资料 | SharedPreferences / 数据库 |

本例报告根据 Intent 重新计算，所以旋转后仍能显示；数据库只在主页面有效提交时写入，避免报告 onCreate 因旋转再执行时重复保存。

小练习：把“只传两个输入、在报告页计算”改成“主页面计算后传 result”。要同时修改 key、接收方式和缺失校验，再测试返回与旋转。


---

# 6. 菜单、图片、中英文、横屏与状态恢复

[上一章](05-activities.md) · [下一章](07-storage.md)

## 6.1 字符串资源和多语言

默认：`res/values/strings.xml`。中文：`res/values-zh/strings.xml`。两边资源 name 相同，内容不同：

```xml
<!-- values/strings.xml -->
<string name="calculate">Calculate</string>
<!-- values-zh/strings.xml -->
<string name="calculate">计算</string>
```

XML 使用 `android:text="@string/calculate"`，Java 使用 `getString(R.string.calculate)`。设备语言为中文时会选择中文资源，否则默认资源提供回退。切换系统语言测试即可；本工程未实现 App 内语言切换按钮。

数组也可本地化。参数位置使用 `%1$s`、`%2$.2f`，翻译时可以调整语序。XML 文字中的 `<` 写成 `&lt;`，`&` 写成 `&amp;`，换行写 `\n`。数组分类顺序必须一致。

## 6.2 图片和形状

PNG/WebP 放 `res/drawable`，文件名如 `status_ok.png`；矢量图用 Vector Asset 或 XML。本例 [ic_ok.xml](../app/src/main/res/drawable/ic_ok.xml) 和 [ic_notice.xml](../app/src/main/res/drawable/ic_notice.xml) 是可缩放矢量。

```java
ImageView image = findViewById(R.id.statusIV);
image.setImageResource(category == 1 ? R.drawable.ic_ok : R.drawable.ic_notice);
image.setContentDescription(labels[category]);
```

`contentDescription` 供读屏使用；不要只靠颜色表达分类。本例用文字、图形共同表达。背景圆角可用 shape：

```xml
<!-- res/drawable/panel.xml -->
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#EEF5FF" />
    <corners android:radius="12dp" />
    <padding android:left="16dp" android:right="16dp"
        android:top="16dp" android:bottom="16dp" />
</shape>
```

再给容器设置 `android:background="@drawable/panel"`。

## 6.3 Options Menu：右上角菜单

完整 XML：[main_menu.xml](../app/src/main/res/menu/main_menu.xml)。在 Activity 中加载并处理：

```java
@Override public boolean onCreateOptionsMenu(android.view.Menu menu) {
    getMenuInflater().inflate(R.menu.main_menu, menu);
    return true;
}
@Override public boolean onOptionsItemSelected(android.view.MenuItem item) {
    if (item.getItemId() == R.id.menu_clear) {
        clearForm();
        return true;
    }
    return super.onOptionsItemSelected(item);
}
```

本项目主题自带 ActionBar，所以能显示右上角溢出菜单；如果换成 NoActionBar，必须配套工具栏或改回带 ActionBar 的主题。新版 AGP 的 R.id 可能不是编译期常量，使用 `if` 判断比 `switch/case R.id.xxx` 更容易跨版本迁移。

## 6.4 Context Menu：长按菜单

三步：

1. `onCreate` 调用 `registerForContextMenu(heightET)`。
2. 重写 `onCreateContextMenu`，inflate `R.menu.input_context`。
3. 重写 `onContextItemSelected`，点击示例项后给输入框 `setText`。

完整实现见 MainActivity。长按身高框出现“填入示例”，与普通点击按钮、右上角 Options Menu 是不同事件。

## 6.5 横竖屏

本项目采用可滚动纵向布局，两个方向都能访问完整内容。若题目明确要求横屏双栏：

1. 在 res 新建 Android Resource Directory，类型 layout，增加 Orientation = Landscape，得到 `layout-land`。
2. 创建同名 `activity_main.xml`；横屏根容器可改成 horizontal LinearLayout，左右两列宽度设 0dp、weight 为 1。
3. 两份布局保留相同业务控件 ID 和兼容类型，Java 不需要写两套。
4. 同样为报告页添加横屏布局（题目要求时）。

示意外壳，两个内部列中还需放完整控件：

```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="horizontal">
    <LinearLayout android:layout_width="0dp" android:layout_height="match_parent"
        android:layout_weight="1" android:orientation="vertical" />
    <LinearLayout android:layout_width="0dp" android:layout_height="match_parent"
        android:layout_weight="1" android:orientation="vertical" />
</LinearLayout>
```

这只是结构示意，不能替代有输入、按钮和 ID 的完整布局。不建议为了绕过重建而锁定竖屏，除非题目要求。

## 6.6 恢复状态

带唯一 ID 的 EditText/RadioGroup 等通常会由系统保存恢复。本例只在 `savedInstanceState == null` 时读取偏好设置，防止旋转时把用户尚未提交的新输入覆盖为旧资料。

TextView 里由程序生成的临时结果或自定义字段，可自己保存：

```java
private String resultText = "";
@Override protected void onSaveInstanceState(Bundle outState) {
    outState.putString("result_text", resultText);
    super.onSaveInstanceState(outState);
}
// 放在 onCreate、setContentView 之后：
// if (savedInstanceState != null) {
//     resultText = savedInstanceState.getString("result_text", "");
//     resultTV.setText(resultText);
// }
```

别把大量历史记录或 Bitmap 放入 Bundle。保存旋转状态和保存重启后的数据是不同任务，后者见下一章。


---

# 7. SharedPreferences、SQLite 与历史记录

[上一章](06-resources-state.md) · [下一章](08-adapt-exercises.md)

本章是额外评分点。题目没要求存储时，可先完成双页面主链路。源码已集成保存身高/年龄/性别和每天一条 BMI 历史，便于完整练习。

## 7.1 什么时候用哪种存储

| 需求 | 课堂直接实现 |
|---|---|
| 记住身高、主题等少量键值 | SharedPreferences |
| 多天记录、按日期查询、去重 | SQLiteOpenHelper |
| 转屏后保留尚未提交输入 | 视图状态 / savedInstanceState |

官方现代项目更推荐 DataStore 和 Room；本教程采用原生 Java API 讲清考试常见原理，不需要额外库。参考 [SharedPreferences 官方说明](https://developer.android.com/training/data-storage/shared-preferences) 和 [SQLite 官方说明](https://developer.android.com/training/data-storage/sqlite)。

## 7.2 保存与恢复资料

```java
SharedPreferences prefs = getSharedPreferences("profile", MODE_PRIVATE);
prefs.edit()
    .putString("height", "175")
    .putString("age", "20")
    .putInt("gender", 0)
    .apply();
String remembered = prefs.getString("height", "");
```

同名文件、同名 key、同种类型才能读回。第二个参数是缺失时默认值。`apply()` 立即更新内存并异步写磁盘；`commit()` 同步写入并返回是否成功，通常不要在主线程等待大量写入。

本例有效提交后才保存；冷启动恢复身高、年龄、性别，**不恢复体重**。清空按钮只清当前表单，下一次冷启动仍能恢复已保存资料。若题目要求“忘记全部资料”，用 `prefs.edit().clear().apply()`，并同时清 UI；它不会删除 SQLite 历史。

不要在 onDestroy 才保存重要资料，因为进程终止不保证调用它。旋转和冷启动恢复顺序见上一章。

## 7.3 SQLite 建表

完整 [BmiDbHelper.java](../app/src/main/java/com/example/exam/bmi/BmiDbHelper.java)。继承 SQLiteOpenHelper，构造传数据库名和版本，`onCreate` 第一次创建数据库时建表：

```sql
CREATE TABLE daily_bmi (
    day TEXT PRIMARY KEY,
    bmi REAL NOT NULL
)
```

`day` 使用 `yyyy-MM-dd`，零填充后文本排序与日期顺序一致。day 是主键，所以每天只能一条；同日重复计算用 `CONFLICT_REPLACE` 保留最新值。

如果题目要求每次计算都留记录，应改为自增 `_id` 主键 + 时间戳，不能继续把 day 当唯一键。

## 7.4 用 ContentValues 插入

```java
ContentValues values = new ContentValues();
values.put("day", day);
values.put("bmi", bmi);
long rowId = db.insertWithOnConflict("daily_bmi", null, values,
        SQLiteDatabase.CONFLICT_REPLACE);
// rowId == -1 表示写入失败；需要显示保存状态的题目应处理它。
```

本例在 MainActivity 有效提交时保存，不在报告页 onCreate 保存。报告旋转时只重算展示，不产生额外业务写入。SharedPreferences 与 SQLite 是两次独立写入，本教学版没有把它们作为一个原子事务。

## 7.5 最近 30 个自然日，不是最近 30 条

```java
Calendar start = Calendar.getInstance();
start.add(Calendar.DAY_OF_YEAR, -29);
// 筛选 day >= first AND day <= today，按 day ASC。
```

“今天 + 前 29 天”合计 30 个日期。若直接减 30 再包含今天，就会多一天。查询还限制 `<= today`，避免设备日期变化后显示未来记录。历史中没有记录的日期不会自动补成 0。

```java
try (Cursor cursor = db.query("daily_bmi", new String[]{"day", "bmi"},
        "day >= ? AND day <= ?", new String[]{first, today},
        null, null, "day ASC")) {
    while (cursor.moveToNext()) {
        String day = cursor.getString(0);
        double bmi = cursor.getDouble(1);
        // 转成 Entry，交给界面显示。
    }
}
```

使用 `?` 和参数数组，避免把输入拼进 SQL；try-with-resources 自动关闭 Cursor。本例查询结束后关闭 helper，HistoryActivity 接收内存里的列表再显示。

## 7.6 显示历史

本例使用 ScrollView + TextView，最多 30 行，便于理解与无依赖构建；空列表显示“暂无记录”。规模大或题目指定列表组件时，可用 ListView / RecyclerView，后者需要对应依赖和 Adapter。

数据库当前版本为 1；若改表结构，必须增加版本并写 `onUpgrade` 迁移。不要照抄“DROP TABLE 然后重建”到需要保留历史的题目；卸载 App 或清除数据也会丢记录。

本教学版只处理最多 30 天的小数据，数据库打开/查询简写在 UI 线程。生产环境或题目明确要求异步时，使用 Executor 执行数据库操作，再 `runOnUiThread` 更新控件；不要把耗时查询或网络请求直接放入点击回调。

练习验收：同一天计算两次，历史只一行且是第二次结果；关掉后重新打开，资料恢复但体重为空；旋转报告，历史不增加；空历史页不崩溃。


---

# 8. 把 BMI 改成别的题目：迁移方法和完整温度例子

[上一章](07-storage.md) · [下一章](09-troubleshooting.md)

## 8.1 保留流程，替换题目规则

| 题目 | 输入 | 公式示例 | 特别注意 |
|---|---|---|---|
| 摄氏转华氏 | 摄氏温度 | `c * 9.0 / 5.0 + 32` | 可为负数，不能用“必须正数”的通用校验 |
| 华氏转摄氏 | 华氏温度 | `(f - 32) * 5.0 / 9.0` | 括号、整数除法 |
| 汇率转换 | 金额、题给汇率 | `amount * rate` | 先确认报价方向，按题目保留小数 |
| 总分与等级 | 多科成绩、权重 | `score1 * 0.4 + score2 * 0.6` | 成绩范围、权重总和、边界 |
| 小费和均摊 | 金额、比例、人数 | `bill * (1 + tip / 100.0) / people` | 人数 >0，百分数单位 |
| 圆面积 | 半径 | `Math.PI * r * r` | 不要写 `r ^ 2`，Java 的 ^ 是异或 |
| 贷款月供 | 本金、月利率、期数 | 依题目公式 | 利率为 0 需独立处理、避免除 0 |

换题时逐项改：标签/单位 → 控件数量和键盘 → 解析类型 → 范围 → 公式 → 分类 → Intent key → 输出格式 → 测试数据。不要只把 App 标题改掉。

## 8.2 一个可以自己新建的单页温度计算器

在 Java Views 练习项目里，把下面两份文件放到对应位置。示例包名固定为 `com.example.temperature`，若你的项目包名不同，改 Java 第一行；Manifest 注册 `.MainActivity`，application 使用平台 Activity 兼容主题（如 `@android:style/Theme.Material.Light`）。保留新项目自己的构建版本配置。

`res/layout/activity_main.xml`：

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="vertical" android:padding="24dp">
    <EditText android:id="@+id/tempET" android:layout_width="match_parent"
        android:layout_height="wrap_content" android:hint="Celsius"
        android:inputType="numberDecimal|numberSigned" />
    <Button android:id="@+id/convertBtn" android:layout_width="match_parent"
        android:layout_height="wrap_content" android:text="Convert to Fahrenheit" />
    <TextView android:id="@+id/resultTV" android:layout_width="match_parent"
        android:layout_height="wrap_content" android:textSize="24sp" />
</LinearLayout>
```

`MainActivity.java`：

```java
package com.example.temperature;

import android.app.Activity;
import android.os.Bundle;
import android.widget.EditText;
import android.widget.TextView;
import java.util.Locale;

public class MainActivity extends Activity {
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        EditText input = findViewById(R.id.tempET);
        TextView output = findViewById(R.id.resultTV);
        if (state != null) output.setText(state.getString("result", ""));
        findViewById(R.id.convertBtn).setOnClickListener(v -> {
            String s = input.getText().toString().trim();
            if (s.isEmpty()) { input.setError("Required"); return; }
            double c;
            try { c = Double.parseDouble(s); }
            catch (NumberFormatException e) { input.setError("Invalid number"); return; }
            if (Double.isNaN(c) || Double.isInfinite(c) || c < -273.15) {
                input.setError("Must be finite and at least -273.15 Celsius"); return;
            }
            double f = c * 9.0 / 5.0 + 32;
            if (Double.isInfinite(f)) { input.setError("Value too large"); return; }
            output.setText(String.format(Locale.getDefault(), "%.2f °F", f));
        });
    }
    @Override protected void onSaveInstanceState(Bundle out) {
        out.putString("result", ((TextView) findViewById(R.id.resultTV)).getText().toString());
        super.onSaveInstanceState(out);
    }
}
```

验证：0→32、100→212、-40→-40、-273.15→-459.67；空值和低于绝对零度的输入提示错误；旋转保留输入和输出。该片段为独立练习，未编入仓库主工程；正式多语言版本再提取字符串。

## 8.3 两道限时训练

**练习 A：成绩计算器，30 分钟**

- 输入平时分和考试分（0–100），计算总分 = 40% 平时 + 60% 考试。
- ≥80 为 A，≥70 为 B，≥60 为 C，其余 D。
- 第二页显示两项原分、总分和等级，按钮返回。
- 测试：平时 80、考试 70 → 总分 74、B；再测 59.99、60、70、80 的边界。

**练习 B：小费均摊，40 分钟**

- 输入账单、小费百分比、人数，显示含小费总额和人均金额。
- 账单 ≥0、小费 0–100、人数为正整数；保留两位小数。
- 增加清空、关于菜单和中英文资源。
- 测试：100、10%、2 人 → 总额 110、人均 55；人数 0 和 2.5 必须报错。

训练目标：关掉源码，按题目自己写；卡住时只查相关章节，再继续。最后用测试数据检查行为，不能只看界面像不像。


---

# 9. 报错排查、Logcat、APK 与提交

[上一章](08-adapt-exercises.md) · [下一章](10-extensions.md)

## 9.1 环境与同步

| 报错/现象 | 排查与解决 |
|---|---|
| SDK location not found | SDK Manager 检查路径；根目录 local.properties 配 `sdk.dir=D:/.../Sdk` |
| Failed to find Platform SDK ... 32 | SDK Platforms 安装 API 32；不要把 minSdk 当 compileSdk |
| License ... not accepted | SDK Manager 重新安装/接受许可，或 sdkmanager --licenses |
| Could not resolve ... / UnknownHostException | 检查联网、IDE/Gradle 代理、仓库是否含 google/mavenCentral；查看哪个域名失败 |
| No cached version available for offline mode | 退出 Gradle Offline 模式，联网完成一次构建；SDK 缓存与 Gradle 依赖缓存不是一回事 |
| Gradle requires JDK... / Unsupported class file major version | 核对 JDK、Gradle、AGP 组合；IDE JDK 与终端 JAVA_HOME 分别检查 |
| Minimum supported Gradle version ... | 看根 build.gradle 插件版本与 wrapper properties 是否配套 |
| 最新 IDE 不支持旧 AGP | 看第 1 章迁移方式，保留现代新项目构建配置迁入 Java/XML |
| 安装完 SDK 仍失败 | Build-Tools、平台、系统镜像是不同组件，按缺什么补什么 |

先读具体错误，不要一上来删除所有缓存或重装 Studio。缓存齐全时再用 `--offline`；缺缓存时它一定不能帮你下载。

## 9.2 编译错误

| 错误 | 常见原因 |
|---|---|
| `Cannot resolve symbol R` | XML 资源编译先失败；Build 窗口找首条 AAPT 错误；误导入 android.R；包名不一致 |
| `resource ... not found` | 名称拼错、文件位置不对、默认 values 缺条目 |
| `Android resource linking failed` | 属性不适用、XML 未转义、资源引用失效 |
| `constant expression required` | 新版 R.id 非 final，switch 改 if |
| Java 的类/方法找不到 | import 错、类名与文件名不一致、删文件后仍有引用 |
| `uses-sdk:minSdkVersion ...` | 新加依赖最低 API 高于项目，检查题目与依赖要求 |

修改资源后等待 IDE 索引。Build 可以成功但编辑器仍红时，再 Sync 或重开文件，别为了消除红线改错代码。

## 9.3 闪退看 Logcat

1. 底部打开 Logcat，选择运行设备和本 App 进程；旧版 Studio 选择包名，新版可用 `package:mine`（按该版本筛选语法）。
2. 清掉旧日志，复现一次崩溃。
3. 搜索 `FATAL EXCEPTION` / `AndroidRuntime`，找到 `Caused by`。
4. 定位第一条属于自己包名的 `MainActivity.java:行号`，点击跳到代码。

| 异常 | 最先检查 |
|---|---|
| NullPointerException | findViewById 返回 null？布局设对了吗？控件只在另一个方向布局里？ |
| NumberFormatException | 空值、非法数字、int 输入含小数；加解析前检查和 catch |
| Resources.NotFoundException | 是否 `setText(整数)` 被当成资源 ID？ |
| ActivityNotFoundException | Manifest 漏注册、类名错误 |
| ClassCastException | XML 是 TextView，Java 却当 EditText？传参类型是否一致？ |
| IllegalStateException 要求 AppCompat theme | Activity 类与主题不配套 |
| SQLiteException no such column | 改表结构但未升级/迁移数据库 |

错误搜索例子：`Android java EditText setText int Resources NotFoundException`。优先查 [Android 官方文档](12-official-references.md)，保留错误类型与关键句，个人路径可省略。

## 9.4 结果错但不崩溃

检查单位、运算顺序和整数除法。例如 `70 / (175 * 175)` 与 `70 / (1.75 * 1.75)` 差 10000 倍；`9 / 5` 是 1，`9.0 / 5.0` 才是 1.8。比较字符串内容用 `.equals()`，不要用 `==`。

可在公式前后 `android.util.Log.d("BMI", "height=" + height + ", bmi=" + bmi);`，或在行号边点断点并 Debug。遇到 Infinity/NaN，检查除数是否 0、是否过早转换或溢出。

## 9.5 构建和找到 APK

Windows 项目根目录：

```powershell
.\gradlew.bat assembleDebug
.\gradlew.bat lintDebug
```

IDE 旧版通常是 Build → Build Bundle(s) / APK(s) → Build APK(s)，新版菜单可能叫 Generate APKs；按菜单搜索 APK。Debug APK 输出：`app/build/outputs/apk/debug/app-debug.apk`。debug 已自动签名，课堂通常可以安装；如果要求 release 或签名包，以题目为准。

```powershell
& 'D:\Program\Android\Sdk\platform-tools\adb.exe' install -r '.\app\build\outputs\apk\debug\app-debug.apk'
```

`INSTALL_FAILED_OLDER_SDK`：设备 API 太低；`UPDATE_INCOMPATIBLE`：已有同包名 App 的签名不同，确认旧数据可丢弃后才卸载旧版再装；`VERSION_DOWNGRADE`：版本号比已有包低，检查测试包来源。

## 9.6 提交前

- 保存全部文件，用真实设备跑一次完整流程，测试非法输入。
- 确认 APK 是最后一次修改后构建的，最好重新安装验证。
- 源码 ZIP 包括 app/src、Gradle 配置、wrapper JAR 和脚本。
- 源码通常不需要 `.gradle/`、`.idea/`、各级 build、local.properties；按课程明确要求调整。
- 截图按题目命名并保留输入页、报告页以及特别要求的语言/方向/菜单。
- 如果同时交源码和 APK，确保两者版本一致，不要只交截图或只有 APK。


---

# 10. 选学：架构、儿童表和趋势图

[上一章](09-troubleshooting.md) · [下一章](11-verification.md)

本章根据已有 BMI 作业涉及的知识点补充阅读。**本仓库主工程是平台 Activity 的教学版，没有集成 MVVM、儿童分类或趋势图。** 这些功能以题目要求为准，先完成基础主链路。

## 10.1 MVP / MVVM / MVI 怎么区分

| 架构 | 流程 | BMI 可以怎样分工 |
|---|---|---|
| MVP | View 事件 → Presenter → Model → Presenter 更新 View | Activity 处理控件；Presenter 校验和调模型；Calculator 是 Model |
| MVVM | View 提交事件 → ViewModel 更新状态 → View 观察渲染 | ViewModel 暴露 LiveData；Activity observe 后刷新报告 |
| MVI | 用户 Intent → Reducer/处理器 → 新 State → 渲染 | 输入、提交、清空均是事件；一个 UiState 表示当前页面 |

这里 MVI 的 Intent 是“用户意图/事件”，不等于 Android 启动页面的 `android.content.Intent`。

本项目把公式独立为 Calculator，但这不自动等于完整 MVP/MVVM。如果题目指定架构，评分可能看职责分离、状态来源和更新路径，不能只把类名改成 ViewModel。

MVVM 的典型观察写法（**需在支持 Lifecycle 的 AndroidX Activity 中并添加对应依赖**）：

```java
// 示意，vm 的类和依赖必须另行实现，不是本仓库可直接粘贴运行的代码。
// vm.getResult().observe(this, result -> resultTV.setText(result));
// calculateButton.setOnClickListener(v -> vm.calculate(heightText, weightText));
```

ViewModel 不持有 Activity/View；配置变化保留状态与进程重建恢复仍是不同问题。涉及 SavedStateHandle 时按所用 AndroidX 版本参考官方 API。

## 10.2 原 BMI 作业的儿童表如何接入

原项目曾按年龄和性别采用不同分类表。本例没有把那些表当作通用标准发布。若考试题附表，按题表录入并注明年龄端点：

```java
// 结构示意：四列阈值，实际数据必须来自题目。
// double[][] boys = { ... };
// double[][] girls = { ... };
// int row = age - firstSupportedAge;
// double[] limits = genderCode == 0 ? boys[row] : girls[row];
// if (bmi < limits[0]) ...
```

重点检查：最小/最大年龄、成人起始年龄、性别选择、每个阈值到底含不含等号、数组行数是否覆盖全部年龄。本教学版 `age >=18` 的校验也要改，不能只新增表却仍拒绝儿童输入。

## 10.3 Canvas 趋势图怎么设计

如果题目要求历史曲线，可创建自定义 View，把第 7 章日期/BMI Entry 列表作为数据源：

1. 自定义类继承 `android.view.View`，实现 `Context` 与 `Context, AttributeSet` 构造（XML 加载需要后者）。
2. 用 `Paint` 在 `onDraw(Canvas canvas)` 画坐标轴、点、线、标签。
3. x 坐标按日期差映射：`left + daysFromStart / 29f * plotWidth`，而不是简单按列表下标均分；没有测量的日期才会留下实际时间间隔。
4. y 坐标：`bottom - (bmi - minY) / (maxY - minY) * plotHeight`；注意屏幕 y 向下增长。
5. `maxY == minY` 时扩大显示范围，避免除 0；0 点显示空态、1 点只画点。
6. setData 时复制数据并 `invalidate()`；画笔和常用对象提前创建，避免 onDraw 频繁分配。
7. 大小取 View 实际宽高和 padding，dp/sp 转换用于线宽、文字和边距。

可以先用题目允许的固定样例数据验证日期间距，但不要将演示数据伪装为用户真实记录。主项目当前历史页仅是文本列表，已经可以演示持久化与每日去重。

## 10.4 如果题目涉及网络

只有明确要求时再加：Manifest `INTERNET` 权限、后台线程请求、超时、异常和空结果处理、返回主线程更新 UI。普通 BMI 公式和本地 SQLite 不需要联网，也不需要网络权限。本教学工程未加入任何 AI 或外部服务调用。


---

# 11. 验收用例与验证记录

[上一章](10-extensions.md) · [官方资料](12-official-references.md)

## 11.1 你考试前应手动跑的表

| 操作 | 期望结果 |
|---|---|
| 空表点计算 | 标出第一个必填项，不跳转 |
| 身高 175、体重 70、年龄 20、男 | 22.86、正常、详情正确 |
| 身高 200、体重 100、年龄 20、女 | 25.00、超重 |
| 0 或超范围的身高/体重 | 提示范围错误 |
| 粘贴 abc、小数点多次、NaN/Infinity | 拒绝解析或范围校验，不崩溃 |
| 年龄 17、121、20.5 | 成人示例范围/整数校验错误 |
| 性别未选 | 提示选择，不跳转 |
| 报告返回 | 回原输入页，返回栈不新增主页面 |
| 清空 | 当前输入和性别清空；资料/历史不删除 |
| 输入未提交就旋转 | 输入与单选恢复，不被旧偏好覆盖 |
| 报告旋转 | 结果仍正确，不新增历史 |
| 切换系统中英文 | 文案与分类随资源变化 |
| 横屏、键盘弹出、放大字体 | 所有内容可滚动访问 |
| 右上角关于 / 清空 | 相应弹窗或清空动作 |
| 长按身高输入框 | 菜单项可填入 175/70/20/男 |
| 当天提交两次 | 历史每天一行，显示最新结果 |
| 关 App 重开 | 身高/年龄/性别恢复，体重为空 |
| 首次打开历史（无数据） | 显示空态 |

边界要按公式原值测：18.499999 / 18.5 / 24.999999 / 25 / 29.999999 / 30。项目自带纯 Java 检查覆盖这些分类边界。

## 11.2 可重复的命令

```powershell
.\scripts\test-model.ps1 -JavaHome '你的JDK目录'
.\gradlew.bat assembleDebug lintDebug
```

模型检查在 `verification/local/model` 生成 class 文件，目录不上传。lint 报告通常在 `app/build/reports/lint-results-debug.html`；不要把 lint 等同于真实运行验收。

## 11.3 本次实际执行

构建和设备验证的最终结果记录在 [verification/RESULTS.md](../verification/RESULTS.md)。仅把实际运行的内容标为通过；本章手动表是建议验收清单，不代表每项均已由自动化执行。


---

# 12. 官方资料入口

[回首页](../README.md)

以下是 Android 官方文档，用于核对安装、API 和版本兼容性。教材流程是为本项目组织的独立讲解，菜单名称可能随 Studio 版本改变。

| 要查什么 | 官方入口 |
|---|---|
| 下载与安装 | [Android Studio](https://developer.android.com/studio) · [安装步骤](https://developer.android.com/studio/install) |
| 国内官方站 | [Android Developers 中国站](https://developer.android.google.cn/) |
| SDK Manager | [更新 IDE 与 SDK 工具](https://developer.android.com/studio/intro/update) |
| 命令行装 SDK | [sdkmanager](https://developer.android.com/tools/sdkmanager) |
| 本项目旧构建组合 | [AGP 7.3 兼容性](https://developer.android.com/build/releases/agp-7-3-0-release-notes) |
| 可选迁移组合 | [AGP 8.9 兼容性](https://developer.android.com/build/releases/agp-8-9-0-release-notes) |
| XML 与 View 布局 | [Layouts in views](https://developer.android.com/develop/ui/views/layout/declaring-layout) |
| Activity 与注册 | [Introduction to activities](https://developer.android.com/guide/components/activities/intro-activities) |
| Intent | [Intents and intent filters](https://developer.android.com/guide/components/intents-filters) |
| 菜单 | [Add menus](https://developer.android.com/develop/ui/views/components/menus) |
| 状态恢复 | [Save UI states](https://developer.android.com/topic/libraries/architecture/saving-states) |
| 字符串资源 | [String resources](https://developer.android.com/guide/topics/resources/string-resource) |
| SharedPreferences | [Save simple data](https://developer.android.com/training/data-storage/shared-preferences) |
| SQLite | [Save data using SQLite](https://developer.android.com/training/data-storage/sqlite) |
| 新 targetSdk 的系统栏 | [Edge-to-edge](https://developer.android.com/develop/ui/views/layout/edge-to-edge) |
| ADB | [Android Debug Bridge](https://developer.android.com/tools/adb) |
| 调试 | [Logcat](https://developer.android.com/studio/debug/logcat) |

考试搜索时用“Android Java + 控件/异常名”，优先保留 Java/XML 和相同版本语境。看到 Kotlin/Compose 示例时先确认是否适用于当前题目，别把不同 UI 路线直接拼接。


---

# 附录：核心 Java 与 XML 完整源码


## app/src/main/java/com/example/exam/bmi/BmiCalculator.java

```java
package com.example.exam.bmi;

/** Pure Java: keep the formula separate from Android widgets. */
public final class BmiCalculator {
    private BmiCalculator() { }

    public static double calculate(double heightCm, double weightKg) {
        if (Double.isNaN(heightCm) || Double.isInfinite(heightCm) || heightCm <= 0
                || Double.isNaN(weightKg) || Double.isInfinite(weightKg) || weightKg <= 0) {
            throw new IllegalArgumentException("Height and weight must be finite and positive");
        }
        double heightM = heightCm / 100.0;
        double result = weightKg / (heightM * heightM);
        if (Double.isNaN(result) || Double.isInfinite(result) || result <= 0) {
            throw new IllegalArgumentException("Result is outside the supported numeric range");
        }
        return result;
    }

    // Teaching thresholds only. Replace these with the table supplied in the exam.
    public static int category(double bmi) {
        if (Double.isNaN(bmi) || Double.isInfinite(bmi) || bmi <= 0) {
            throw new IllegalArgumentException("Invalid BMI");
        }
        if (bmi < 18.5) return 0;
        if (bmi < 25.0) return 1;
        if (bmi < 30.0) return 2;
        return 3;
    }
}
```


## app/src/main/java/com/example/exam/bmi/BmiDbHelper.java

```java
package com.example.exam.bmi;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.List;
import java.util.Locale;

/** Small classroom dataset; see the storage chapter for background-thread guidance. */
public class BmiDbHelper extends SQLiteOpenHelper {
    public static class Entry {
        public final String day;
        public final double bmi;
        Entry(String day, double bmi) { this.day = day; this.bmi = bmi; }
    }

    public BmiDbHelper(Context context) { super(context, "bmi.db", null, 1); }

    @Override public void onCreate(SQLiteDatabase db) {
        db.execSQL("CREATE TABLE daily_bmi (day TEXT PRIMARY KEY, bmi REAL NOT NULL)");
    }

    @Override public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        // Version 1 only. Add explicit migrations here before increasing the version.
        throw new IllegalStateException("No migration defined for this teaching database");
    }

    public void saveToday(double bmi) {
        String day = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Calendar.getInstance().getTime());
        ContentValues values = new ContentValues();
        values.put("day", day);
        values.put("bmi", bmi);
        getWritableDatabase().insertWithOnConflict("daily_bmi", null, values,
                SQLiteDatabase.CONFLICT_REPLACE);
    }

    public List<Entry> recent30Days() {
        Calendar start = Calendar.getInstance();
        start.add(Calendar.DAY_OF_YEAR, -29); // Inclusive: today + 29 previous dates.
        String first = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(start.getTime());
        String today = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Calendar.getInstance().getTime());
        List<Entry> rows = new ArrayList<>();
        try (Cursor c = getReadableDatabase().query("daily_bmi", new String[]{"day", "bmi"},
                "day >= ? AND day <= ?", new String[]{first, today}, null, null, "day ASC")) {
            while (c.moveToNext()) rows.add(new Entry(c.getString(0), c.getDouble(1)));
        }
        return rows;
    }
}
```


## app/src/main/java/com/example/exam/bmi/HistoryActivity.java

```java
package com.example.exam.bmi;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import java.util.List;

public class HistoryActivity extends Activity {
    @Override protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_history);
        List<BmiDbHelper.Entry> rows;
        try (BmiDbHelper db = new BmiDbHelper(this)) { rows = db.recent30Days(); }
        StringBuilder text = new StringBuilder();
        for (BmiDbHelper.Entry row : rows) text.append(getString(R.string.history_row, row.day, row.bmi));
        ((TextView) findViewById(R.id.historyTV)).setText(
                rows.isEmpty() ? getString(R.string.no_history) : text.toString());
        findViewById(R.id.historyBackBtn).setOnClickListener(v -> finish());
    }
}
```


## app/src/main/java/com/example/exam/bmi/MainActivity.java

```java
package com.example.exam.bmi;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.view.ContextMenu;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.widget.EditText;
import android.widget.RadioGroup;

public class MainActivity extends Activity {
    public static final String EXTRA_HEIGHT = "height_cm";
    public static final String EXTRA_WEIGHT = "weight_kg";
    public static final String EXTRA_AGE = "age";
    public static final String EXTRA_GENDER = "gender_code";
    private EditText heightET, weightET, ageET;
    private RadioGroup genderGroup;
    private SharedPreferences preferences;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        heightET = findViewById(R.id.heightET);
        weightET = findViewById(R.id.weightET);
        ageET = findViewById(R.id.ageET);
        genderGroup = findViewById(R.id.genderGroup);
        preferences = getSharedPreferences("profile", MODE_PRIVATE);
        // Restore preferences only on a fresh launch. Rotation restores view state itself.
        if (savedInstanceState == null) {
            heightET.setText(preferences.getString("height", ""));
            ageET.setText(preferences.getString("age", ""));
            int gender = preferences.getInt("gender", -1);
            if (gender == 0) genderGroup.check(R.id.maleRB);
            if (gender == 1) genderGroup.check(R.id.femaleRB);
        }
        findViewById(R.id.reportBtn).setOnClickListener(v -> openReport());
        findViewById(R.id.clearBtn).setOnClickListener(v -> clearForm());
        findViewById(R.id.historyBtn).setOnClickListener(v ->
                startActivity(new Intent(this, HistoryActivity.class)));
        registerForContextMenu(heightET); // Long press the height field.
    }

    private void openReport() {
        String heightText = heightET.getText().toString().trim();
        String weightText = weightET.getText().toString().trim();
        String ageText = ageET.getText().toString().trim();
        if (heightText.isEmpty()) { fail(heightET, R.string.required); return; }
        if (weightText.isEmpty()) { fail(weightET, R.string.required); return; }
        if (ageText.isEmpty()) { fail(ageET, R.string.required); return; }
        double height, weight;
        int age;
        try { height = Double.parseDouble(heightText); }
        catch (NumberFormatException e) { fail(heightET, R.string.invalid_number); return; }
        try { weight = Double.parseDouble(weightText); }
        catch (NumberFormatException e) { fail(weightET, R.string.invalid_number); return; }
        try { age = Integer.parseInt(ageText); }
        catch (NumberFormatException e) { fail(ageET, R.string.invalid_number); return; }
        // These ranges belong to this adult teaching demo, not to every BMI assignment.
        if (Double.isNaN(height) || Double.isInfinite(height) || height < 50 || height > 250) {
            fail(heightET, R.string.height_range); return;
        }
        if (Double.isNaN(weight) || Double.isInfinite(weight) || weight < 2 || weight > 500) {
            fail(weightET, R.string.weight_range); return;
        }
        if (age < 18 || age > 120) { fail(ageET, R.string.age_range); return; }
        int checked = genderGroup.getCheckedRadioButtonId();
        if (checked == -1) {
            new AlertDialog.Builder(this).setMessage(R.string.choose_gender)
                    .setPositiveButton(android.R.string.ok, null).show();
            return;
        }
        int gender = checked == R.id.maleRB ? 0 : 1;
        preferences.edit().putString("height", heightText).putString("age", ageText)
                .putInt("gender", gender).apply(); // Weight is deliberately not remembered.
        double bmi = BmiCalculator.calculate(height, weight);
        // Save at the submission boundary, not on result-page recreation/rotation.
        try (BmiDbHelper db = new BmiDbHelper(this)) {
            db.saveToday(bmi);
        }
        Intent intent = new Intent(this, ReportActivity.class);
        Bundle data = new Bundle();
        data.putDouble(EXTRA_HEIGHT, height);
        data.putDouble(EXTRA_WEIGHT, weight);
        data.putInt(EXTRA_AGE, age);
        data.putInt(EXTRA_GENDER, gender);
        intent.putExtras(data);
        startActivity(intent);
    }

    private void fail(EditText field, int message) {
        field.setError(getString(message));
        field.requestFocus();
    }

    private void clearForm() {
        heightET.setText(""); weightET.setText(""); ageET.setText("");
        heightET.setError(null); weightET.setError(null); ageET.setError(null);
        genderGroup.clearCheck();
        heightET.requestFocus();
        // Clears current inputs only. Saved profile and history have separate lifetimes.
    }

    @Override public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.main_menu, menu);
        return true;
    }

    @Override public boolean onOptionsItemSelected(MenuItem item) {
        // Use if rather than switch: resource IDs can be non-final in newer AGP versions.
        if (item.getItemId() == R.id.menu_clear) { clearForm(); return true; }
        if (item.getItemId() == R.id.menu_about) {
            new AlertDialog.Builder(this).setTitle(R.string.about)
                    .setMessage(R.string.about_text)
                    .setPositiveButton(android.R.string.ok, null).show();
            return true;
        }
        return super.onOptionsItemSelected(item);
    }

    @Override public void onCreateContextMenu(ContextMenu menu, View v,
            ContextMenu.ContextMenuInfo menuInfo) {
        super.onCreateContextMenu(menu, v, menuInfo);
        getMenuInflater().inflate(R.menu.input_context, menu);
    }

    // Fixed ASCII numeric samples are input data for Double.parseDouble, not prose.
    @android.annotation.SuppressLint("SetTextI18n")
    @Override public boolean onContextItemSelected(MenuItem item) {
        if (item.getItemId() == R.id.menu_example) {
            heightET.setText("175"); weightET.setText("70"); ageET.setText("20");
            genderGroup.check(R.id.maleRB);
            return true;
        }
        return super.onContextItemSelected(item);
    }
}
```


## app/src/main/java/com/example/exam/bmi/ReportActivity.java

```java
package com.example.exam.bmi;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.widget.ImageView;
import android.widget.TextView;
import android.widget.Toast;

public class ReportActivity extends Activity {
    @Override protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_report);
        Bundle data = getIntent().getExtras();
        if (data == null || !data.containsKey(MainActivity.EXTRA_HEIGHT)
                || !data.containsKey(MainActivity.EXTRA_WEIGHT)
                || !data.containsKey(MainActivity.EXTRA_AGE)
                || !data.containsKey(MainActivity.EXTRA_GENDER)) {
            invalid(); return;
        }
        double height = data.getDouble(MainActivity.EXTRA_HEIGHT);
        double weight = data.getDouble(MainActivity.EXTRA_WEIGHT);
        int age = data.getInt(MainActivity.EXTRA_AGE);
        int gender = data.getInt(MainActivity.EXTRA_GENDER, -1);
        if (age < 18 || age > 120 || (gender != 0 && gender != 1)) { invalid(); return; }
        double bmi;
        try { bmi = BmiCalculator.calculate(height, weight); }
        catch (IllegalArgumentException e) { invalid(); return; }
        int category = BmiCalculator.category(bmi);
        String[] labels = getResources().getStringArray(R.array.categories);
        ((TextView) findViewById(R.id.resultTV)).setText(getString(R.string.bmi_value, bmi));
        ((TextView) findViewById(R.id.categoryTV)).setText(labels[category]);
        ((TextView) findViewById(R.id.detailsTV)).setText(getString(R.string.details,
                height, weight, age, getString(gender == 0 ? R.string.male : R.string.female)));
        ImageView image = findViewById(R.id.statusIV);
        image.setImageResource(category == 1 ? R.drawable.ic_ok : R.drawable.ic_notice);
        image.setContentDescription(labels[category]);
        findViewById(R.id.backBtn).setOnClickListener(v -> finish());
        findViewById(R.id.reportHistoryBtn).setOnClickListener(v ->
                startActivity(new Intent(this, HistoryActivity.class)));
    }

    private void invalid() {
        Toast.makeText(this, R.string.invalid_data, Toast.LENGTH_SHORT).show();
        finish();
    }
}
```


## app/src/main/AndroidManifest.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application android:allowBackup="false" android:label="@string/app_name"
        android:icon="@drawable/ic_ok"
        android:supportsRtl="true" android:theme="@style/AppTheme">
        <activity android:name=".HistoryActivity" android:exported="false" />
        <activity android:name=".ReportActivity" android:exported="false" />
        <activity android:name=".MainActivity" android:exported="true"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```


## app/src/main/res/drawable/ic_notice.xml

```xml
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="64dp" android:height="64dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#9C5300" android:pathData="M1,21h22L12,2z" />
    <path android:fillColor="#FFFFFF" android:pathData="M11,9h2v6h-2zM11,17h2v2h-2z" />
</vector>
```


## app/src/main/res/drawable/ic_ok.xml

```xml
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="64dp" android:height="64dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#1565C0" android:pathData="M9,16.2L4.8,12l-1.4,1.4L9,19 21,7l-1.4,-1.4z" />
</vector>
```


## app/src/main/res/layout/activity_history.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent">
    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
        android:orientation="vertical" android:padding="24dp">
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/history_title" android:textSize="24sp" />
        <TextView android:id="@+id/historyTV" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:textSize="18sp" android:textIsSelectable="true" />
        <Button android:id="@+id/historyBackBtn" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="@string/back" />
    </LinearLayout>
</ScrollView>
```


## app/src/main/res/layout/activity_main.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:fillViewport="true">
    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
        android:orientation="vertical" android:padding="24dp">
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/input_title" android:textSize="24sp" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/demo_scope" android:layout_marginBottom="16dp" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/height" android:labelFor="@id/heightET" />
        <EditText android:id="@+id/heightET" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:minHeight="48dp"
            android:inputType="numberDecimal" android:importantForAutofill="no" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/weight" android:labelFor="@id/weightET" />
        <EditText android:id="@+id/weightET" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:minHeight="48dp"
            android:inputType="numberDecimal" android:importantForAutofill="no" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/age" android:labelFor="@id/ageET" />
        <EditText android:id="@+id/ageET" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:minHeight="48dp"
            android:inputType="number" android:importantForAutofill="no" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/gender" />
        <RadioGroup android:id="@+id/genderGroup" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:orientation="horizontal">
            <RadioButton android:id="@+id/maleRB" android:layout_width="wrap_content"
                android:layout_height="wrap_content" android:minHeight="48dp" android:text="@string/male" />
            <RadioButton android:id="@+id/femaleRB" android:layout_width="wrap_content"
                android:layout_height="wrap_content" android:minHeight="48dp" android:text="@string/female" />
        </RadioGroup>
        <Button android:id="@+id/reportBtn" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="@string/calculate" />
        <Button android:id="@+id/clearBtn" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="@string/clear" />
        <Button android:id="@+id/historyBtn" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="@string/history" />
    </LinearLayout>
</ScrollView>
```


## app/src/main/res/layout/activity_report.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent">
    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
        android:orientation="vertical" android:padding="24dp">
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/result_title" android:textSize="24sp" />
        <ImageView android:id="@+id/statusIV" android:layout_width="64dp"
            android:layout_height="64dp" android:src="@drawable/ic_ok"
            android:contentDescription="@string/result_title" />
        <TextView android:id="@+id/resultTV" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:textSize="32sp" />
        <TextView android:id="@+id/categoryTV" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:textSize="22sp" />
        <TextView android:id="@+id/detailsTV" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:layout_marginTop="16dp" android:textSize="18sp" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/reference_table" android:layout_marginTop="16dp" />
        <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
            android:text="@string/demo_scope" android:layout_marginTop="16dp" />
        <Button android:id="@+id/backBtn" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="@string/back" />
        <Button android:id="@+id/reportHistoryBtn" android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="@string/history" />
    </LinearLayout>
</ScrollView>
```


## app/src/main/res/menu/input_context.xml

```xml
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/menu_example" android:title="@string/use_example" />
</menu>
```


## app/src/main/res/menu/main_menu.xml

```xml
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/menu_clear" android:title="@string/clear" android:showAsAction="never" />
    <item android:id="@+id/menu_about" android:title="@string/about" android:showAsAction="never" />
</menu>
```


## app/src/main/res/values/strings.xml

```xml
<resources>
    <string name="app_name">BMI Java Lab</string>
    <string name="input_title">BMI calculator</string>
    <string name="demo_scope">Adult classroom example (18+). Follow the formulas and thresholds supplied in your question.</string>
    <string name="height">Height (cm)</string>
    <string name="weight">Weight (kg)</string>
    <string name="age">Age (years)</string>
    <string name="gender">Gender (profile only)</string>
    <string name="male">Male</string>
    <string name="female">Female</string>
    <string name="calculate">Calculate / Report</string>
    <string name="clear">Clear inputs</string>
    <string name="history">History</string>
    <string name="back">Back</string>
    <string name="about">About</string>
    <string name="about_text">Java + XML: inputs, validation, Intent, menus, preferences and SQLite. Long press height for sample inputs.</string>
    <string name="use_example">Use example: 175 cm, 70 kg</string>
    <string name="required">Required field</string>
    <string name="invalid_number">Enter a valid number (decimal point: .)</string>
    <string name="height_range">Height must be 50–250 cm</string>
    <string name="weight_range">Weight must be 2–500 kg</string>
    <string name="age_range">This adult example supports ages 18–120</string>
    <string name="choose_gender">Select a gender</string>
    <string name="invalid_data">Missing or invalid report data</string>
    <string name="result_title">BMI report</string>
    <string name="bmi_value">BMI: %1$.2f</string>
    <string name="details">Height: %1$.1f cm\nWeight: %2$.1f kg\nAge: %3$d\nGender: %4$s</string>
    <string name="reference_table">Teaching ranges:\nBMI &lt; 18.5: Underweight\n18.5 ≤ BMI &lt; 25: Normal\n25 ≤ BMI &lt; 30: Overweight\nBMI ≥ 30: Obese</string>
    <string-array name="categories">
        <item>Underweight</item><item>Normal</item><item>Overweight</item><item>Obese</item>
    </string-array>
    <string name="history_title">Last 30 calendar days (one result per day)</string>
    <string name="history_row">%1$s    BMI %2$.2f\n</string>
    <string name="no_history">No saved results yet.</string>
</resources>
```


## app/src/main/res/values/styles.xml

```xml
<resources>
    <!-- Platform Activity pairs with a platform theme. The action bar hosts the menu. -->
    <style name="AppTheme" parent="android:style/Theme.Material.Light">
        <item name="android:fontFamily">sans</item>
        <item name="android:colorAccent">#1565C0</item>
        <item name="android:windowLightStatusBar">true</item>
        <item name="android:statusBarColor">#FFFFFF</item>
        <item name="android:navigationBarColor">#FFFFFF</item>
        <item name="android:windowActionModeOverlay">true</item>
    </style>
</resources>
```


## app/src/main/res/values-zh/strings.xml

```xml
<resources>
    <string name="app_name">BMI Java 实验</string>
    <string name="input_title">BMI 计算器</string>
    <string name="demo_scope">成人课堂示例（18 岁以上）。考试以题目给出的公式和分类表为准。</string>
    <string name="height">身高（cm）</string><string name="weight">体重（kg）</string>
    <string name="age">年龄（岁）</string><string name="gender">性别（个人资料）</string>
    <string name="male">男</string><string name="female">女</string>
    <string name="calculate">计算 / 查看报告</string><string name="clear">清空输入</string>
    <string name="history">历史记录</string><string name="back">返回</string>
    <string name="about">关于</string>
    <string name="about_text">Java + XML：输入、校验、Intent、菜单、偏好设置和 SQLite。长按身高输入框可填入示例。</string>
    <string name="use_example">填入示例：175 cm，70 kg</string>
    <string name="required">此项必填</string><string name="invalid_number">请输入有效数字（小数点用 .）</string>
    <string name="height_range">身高须为 50–250 cm</string><string name="weight_range">体重须为 2–500 kg</string>
    <string name="age_range">本成人示例支持 18–120 岁</string><string name="choose_gender">请选择性别</string>
    <string name="invalid_data">报告数据缺失或无效</string><string name="result_title">BMI 报告</string>
    <string name="bmi_value">BMI：%1$.2f</string>
    <string name="details">身高：%1$.1f cm\n体重：%2$.1f kg\n年龄：%3$d\n性别：%4$s</string>
    <string name="reference_table">教学分类：\nBMI &lt; 18.5：偏瘦\n18.5 ≤ BMI &lt; 25：正常\n25 ≤ BMI &lt; 30：超重\nBMI ≥ 30：肥胖</string>
    <string-array name="categories"><item>偏瘦</item><item>正常</item><item>超重</item><item>肥胖</item></string-array>
    <string name="history_title">最近 30 个自然日（每天保留一个结果）</string>
    <string name="history_row">%1$s    BMI %2$.2f\n</string><string name="no_history">暂无记录，请先计算。</string>
</resources>
```
