# Android Java 上机即用教材：打开工程、理解框架、按位置改题

配套的是五套已经写好的完整工程。先运行，再理解，最后按题目修改。无需先创建页面、补资源或拼代码。

## 0. 先选一套现成源码

| 文件夹 | 已实现的功能 | 示例答案 |
|---|---|---|
| [00-starter](00-starter) | 通用输入、计算、报告、返回框架 | 12+8=20 |
| [01-bmi](01-bmi) | 身高、体重、年龄、性别、BMI分类、记住资料 | 175/70/20/男→22.86 |
| [02-temperature](02-temperature) | 一项温度、双向转换下拉框 | 0°C→32°F |
| [03-grade](03-grade) | 两项分数、40%/60%加权、A–D等级 | 80/70→74、B |
| [04-tip-split](04-tip-split) | 账单、小费百分比、人数、人均金额 | 100/10/2→55 |

每个文件夹都有自己的 wrapper、构建配置、Java、XML和Manifest。可以独立复制到其他位置使用，不依赖上级工程；不需要运行任何 Python 生成器。

不知道题目时拿 **00-starter** 改；已经确定类似BMI，直接拿 **01-bmi** 改。

## 1. 先运行现成工程，不需要重新创建项目

### 安装 IDE、SDK 和 JDK

1. 从 [Android Studio 官网](https://developer.android.com/studio) 或 [官方中国站](https://developer.android.google.cn/studio) 安装。已有能运行原 BMI 的环境就先沿用它。
2. 欢迎页 More Actions → SDK Manager；项目内通常是 Tools → SDK Manager。
3. SDK Platforms 安装 **Android 12L / API 32**。本工程 compileSdk=32，其他API不能代替它。
4. SDK Tools 安装 Platform-Tools；Show Package Details 中安装 **Build-Tools 30.0.3**。建议保留 Command-line Tools。
5. 使用模拟器再装 Android Emulator 和一个系统镜像。接受许可，等下载完成。
6. Settings → Build, Execution, Deployment → Build Tools → Gradle → **Gradle JDK 选 JDK11**。

本套已验证组合：**JDK11 / AGP7.3.1 / Gradle7.4 / compileSdk32 / targetSdk32 / minSdk23**。JDK是编译工具，SDK平台是Android API，系统镜像是模拟器里的系统；三者不是一个东西。

### 下载、解压、Open

1. GitHub 切换到 **exam-ready-java-kit** 分支，Code → Download ZIP；也可下载 archives 中某套独立ZIP。
2. 解压。Android Studio → Open → 选 `exam-kit/01-bmi` 这层目录，内有 settings.gradle、gradlew.bat、app。
3. **不要选app子目录，不要选整个仓库根目录**。根目录是保留的第一版工程。
4. 等 Gradle Sync。首次同步会下载Gradle和插件；装好SDK不代表构建依赖也已下载。
5. 找不到SDK时，IDE选择自己的SDK路径；或在工程根新建 local.properties：

```properties
sdk.dir=D:/Program/Android/Sdk
```

改成你自己的路径。它不会随ZIP分发，避免把原电脑路径带给你。

### 运行和确认

模拟器：Device/AVD Manager → Create Device → 选手机 → 下载系统镜像 → 启动。设备API必须≥23，不要求等于compileSdk32。真机：开启USB调试、连接数据线、手机确认授权。

工具栏选 app 和设备 → Run → 点击“填入示例”→“计算”。核对表中答案，再开始改题。

### 如果学校或你的电脑是新版 Studio

内置JDK不一定是11，IDE也可能不接受旧AGP。可以在该IDE新建 **Empty Views Activity + Java**，保留它自己的构建版本，把本例 `java`、`res` 和Manifest页面声明迁入，namespace/package一起对应。targetSdk35+要按官方文档处理边到边系统栏，不能假设旧布局表现一致。

如果新模板使用AppCompatActivity，要配套AppCompat依赖和主题；本包采用平台Activity/平台主题。已验证的是上面的旧实验组合，未声称所有新版本组合均已验证。详细旧环境排错也可参考 [原安装章（在线）](https://github.com/echo-yufan/EE5415-Android-Java-Tutorial/blob/main/docs/01-setup.md)。

从零创建时：New Project → Empty Views Activity → Language Java。旧版可能叫Empty Activity，要确认生成 `.java` 和 `res/layout/*.xml`；出现 `@Composable` 或 `setContent {}` 属于另一套Compose路线。**用本包时无需先New Project，直接Open即可。**

## 2. Java开发Android App的框架是什么

Java是逻辑语言；Android Framework提供Activity、View、Intent等运行机制。本例采用 **Java + XML Views + Activity**。Android不是先执行你写的main()，而是系统创建组件并调用生命周期方法。

| 名称 | 作用 | 对应本例 |
|---|---|---|
| Activity | 一个屏幕的控制入口 | MainActivity、ResultActivity |
| View | 看得见或能交互的控件 | EditText、Button、TextView、ImageView |
| ViewGroup | 管控件排列的容器 | LinearLayout、ScrollView |
| XML布局 | 声明控件和排版 | activity_main.xml、activity_result.xml |
| Intent | 启动另一个页面并带数据 | 输入页→结果页 |
| Bundle | 保存带名字的键值 | Intent extras、临时页面状态 |
| R | 编译资源后自动生成的标识 | R.id.input1、R.layout.activity_main |
| Manifest | 告诉系统入口、组件、主题、权限 | AndroidManifest.xml |
| Gradle + AGP | 编译Java/XML并打包 | Sync、Run、Build APK |

Android还提供Service、BroadcastReceiver、ContentProvider；普通双页计算器通常不需要这些组件。

### 从桌面图标到报告页的完整流程

```text
点图标
→ 系统读取 Manifest 的 MAIN / LAUNCHER 入口
→ 创建 MainActivity，调用 onCreate
→ setContentView 加载 activity_main.xml
→ findViewById 绑定控件
→ setOnClickListener 注册按钮事件

用户输入后点计算
→ MainActivity.submit()
→ readNumber()：空值、格式、有限数字、范围、整数校验
→ Calculator.calculate(a,b,c,gender,choice)
→ Intent.putExtra(...) 放入原始输入
→ startActivity(...) 打开 ResultActivity
→ ResultActivity.onCreate 读取输入，调用纯公式并生成报告
→ TextView.setText 显示；点返回 → finish() → 原输入页
```

主页面计算一次确认可用，报告页根据输入重算以支持页面重建。Calculator要保持纯函数：同样输入得到同样输出，不在里面写库、发请求或弹窗。

### 这套源码怎样分工

```text
FormConfig.java     收集几个输入？范围？是否启用单选/下拉？
Calculator.java     公式是什么？怎样分类？
MainActivity.java   读取控件、校验、调用公式、启动页面。
ResultActivity.java 接收数据、生成报告、返回。
layout + strings    屏幕怎样摆？标签、单位、文字是什么？
```

这是适合小型上机题的Activity + 独立计算类结构。它没有ViewModel/LiveData，不能冒称完整MVVM。如果题目指定MVP/MVVM，再按要求拆分职责；不是只把类改名就完成架构。

## 3. 完整目录地图：每一层的作用

Android Studio左侧选 **Project** 才最接近真实目录；Android视图会把Java包折叠、把资源合并。

```text
01-bmi/                                  ← Open这一层：完整工程
├─ README.md                             本工程使用说明
├─ settings.gradle                       模块列表、仓库来源
├─ build.gradle                          根配置：AGP插件版本
├─ gradle.properties                     Gradle内存、编码等参数
├─ gradlew                               macOS/Linux构建入口
├─ gradlew.bat                           Windows构建入口
├─ gradle/wrapper/
│  ├─ gradle-wrapper.properties           Gradle版本、下载地址
│  └─ gradle-wrapper.jar                  获取并启动Gradle的小程序
├─ .gitignore                            不提交缓存/本机路径等
├─ .gitattributes                        Git换行规则
├─ local.properties                      本机生成：SDK路径
├─ .idea/                                IDE生成：编辑器配置
├─ .gradle/                              构建生成：Gradle缓存
└─ app/                                  Android应用模块
   ├─ build.gradle                       SDK/namespace/安装ID/Java版本/依赖
   ├─ build/                             生成产物，不在这里改源码
   │  └─ outputs/apk/debug/app-debug.apk  最终debug安装包
   └─ src/main/                          App的正式源码集
      ├─ AndroidManifest.xml             入口、页面、主题、图标、权限
      ├─ java/com/example/examkit/        Java包目录
      │  ├─ FormConfig.java              输入数量、范围、开关、示例
      │  ├─ Calculator.java              公式、分类
      │  ├─ MainActivity.java            输入页行为
      │  └─ ResultActivity.java          报告页行为
      └─ res/                            编译为R标识的Android资源
         ├─ layout/
         │  ├─ activity_main.xml         输入页布局
         │  └─ activity_result.xml       报告页布局
         ├─ values/
         │  ├─ strings.xml               默认英文、格式、数组
         │  └─ styles.xml                主题、颜色、系统栏
         ├─ values-zh/strings.xml        中文对应资源
         ├─ drawable/
         │  ├─ ic_ok.xml                 正常/积极结果图标
         │  └─ ic_notice.xml             提醒图标
         └─ menu/
            ├─ main_menu.xml             右上角菜单
            └─ context_menu.xml          长按标题菜单
```

### 其他常见目录，本模板用不到就没有预建

| 目录 | 作用 |
|---|---|
| res/layout-land | 同名布局的横屏版本；不是另一套Java |
| res/values-night | 深色模式的值资源 |
| res/mipmap-* | 不同密度启动图标；本包用drawable矢量简化 |
| res/xml | 备份规则等配置XML，与layout用途不同 |
| res/raw | 按资源ID读取的原始文本/音频等 |
| res/anim、res/animator | 动画资源 |
| res/font | 字体 |
| src/main/assets | 按文件路径读取的原始文件，使用AssetManager，不是R.id |
| src/test/java | 本地JVM测试，适合纯公式，需要相应测试配置 |
| src/androidTest/java | 在设备运行的Android测试 |
| src/debug | 只参与debug构建的覆盖内容 |
| gradle/libs.versions.toml | 新模板常用版本目录；本包直接固定在build.gradle |
| build/generated | 自动生成的R、BuildConfig等，不能手改 |

Java包路径 `com/example/examkit` 对应第一行 `package com.example.examkit;`；不是三种互不相关的文件类型。不要在build目录修改生成的Java，它会被下次编译覆盖。

## 4. 逐文件讲解和修改入口

### 4.1 settings.gradle：有哪些模块

```groovy
rootProject.name = '01-bmi'
include ':app'
```

google()/mavenCentral()是下载构建插件/依赖的仓库，不是App计算时要访问的网站。换公式通常不碰这里。

### 4.2 两级build.gradle：不要改错文件

根build.gradle固定AGP插件版本；app/build.gradle定义本App：

```groovy
namespace 'com.example.examkit'
compileSdk 32
defaultConfig {
    applicationId 'com.example.examkit.bmi'
    minSdk 23
    targetSdk 32
}
```

- namespace：R等生成类的命名空间；本包Java package都为com.example.examkit。
- applicationId：手机上区分安装包的标识，五套工程各不相同，可以同时安装。
- compileSdk：编译要用哪个SDK平台；必须安装对应API。
- minSdk：最低可运行设备版本。
- targetSdk：声明适配的系统行为规则，不是最低运行版本。
- sourceCompatibility VERSION_1_8：源语法级别，不代表运行Gradle用JDK8。

只改App显示名字去strings.xml。想同时装两个副本才改applicationId；普通换题可保留包名，减少需要同步改动的位置。

### 4.3 AndroidManifest.xml：系统先读它

MainActivity带MAIN/LAUNCHER，是桌面入口；ResultActivity内部启动，exported=false。新增页面必须在application中注册，Java类存在不代表系统已登记。

本例继承android.app.Activity，主题是带ActionBar的android:style/Theme.Material.Light；菜单就显示在ActionBar中。新项目若用AppCompatActivity，需要对应依赖和AppCompat主题。不要只改父类或只换主题。

### 4.4 FormConfig.java：【改1/改2】输入结构和约束

```java
public static final int INPUT_COUNT = 2;
public static final boolean ASK_GENDER = false;
public static final boolean SHOW_CHOICE = false;
public static final double MIN_1 = -1000000;
public static final double MAX_1 = 1000000;
public static final boolean INTEGER_1 = false;
```

INPUT_COUNT只支持1、2、3。隐藏输入不会要求填写，传公式时为0。ASK_GENDER控制单选，SHOW_CHOICE控制现成的Spinner；不需要就关闭，不必删除一堆XML。

上下限均包含。人数：MIN_3=1、INTEGER_3=true；负温度：MIN_1不能设0。INTEGER验证数值是不是整数，所以20.0的数值也视为整数；若题目强制只允许整数字符串，应另改解析规则。

EXAMPLE_1/2/3控制“填入示例”；换题后同步更新。REMEMBER_INPUTS=true开启有效提交后保存、重启恢复；BMI版REMEMBER_SECOND_INPUT=false，不记体重。它不是多条历史数据库。

### 4.5 Calculator.java：【改3/改4】公式与分类

```java
public static double calculate(double a, double b, double c, int gender, int choice) {
    return a + b;
}
```

a/b/c=第1/2/3输入；gender=0男/1女/-1未启用；choice=下拉下标0/1。没用的参数保留即可，这样一般换题不用改两个页面的调用。

BMI公式写成：

```java
double heightM = a / 100.0;
return b / (heightM * heightM);
```

除0、单位对应绝对零度等额外限制可抛IllegalArgumentException，主页面已接错误提示，不会跳转。category返回分类下标，-1不显示分类；0/1/2/3对应strings的category_labels数组。

### 4.6 MainActivity.java：按A–F区阅读

| 区 | 方法/位置 | 作用 |
|---|---|---|
| A | onCreate | 加载XML、找控件、显隐、监听、冷启动恢复 |
| B | submit | 取值、校验、调用公式、跳转 |
| C | submit的保存位置 | 通过校验后才保存，后续数据库也放这里 |
| D | readNumber/invalidInput | 空值→数字→有限值→范围→整数 |
| E | clearInputs/fillExample/rememberInputs/restoreInputs | 清空、示例、偏好 |
| F | 菜单回调 | 右上角菜单、长按标题菜单 |

普通题先改Config/Calculator/strings，不用重新接整条事件流。特殊控件和额外按钮再扩展MainActivity。

### 4.7 ResultActivity.java：【改5】结果显示

按相同key取输入，重算公式，getString(result_format,result)格式化显示。key缺失或计算无效会提示并结束。页面不向外导出，正常接收自己主页面已校验的输入；新增调用方时需保持并验证协议。

图片规则很直观：BMI下标1正常用勾，其他提醒；成绩版A/B用勾。题目有自己的图片规则时改setImageResource条件。返回用finish，不要再启动一个MainActivity。

### 4.8 layout XML：【改6】控件与Java怎样对应

```xml
<EditText android:id="@+id/input1" ... />
```

```java
setContentView(R.layout.activity_main);
EditText input1 = findViewById(R.id.input1);
String text = input1.getText().toString().trim();
```

@+id创建ID，@id引用ID。资源编译生成R.id.input1；R不由你手写。布局选错/ID不存在会得到null。不要误导入android.R；源码中android.R.layout.simple_spinner_item则是有意引用系统下拉布局。

ScrollView只有一个直接子容器，本例内部LinearLayout垂直摆控件。dp用于尺寸、sp用于文字；match_parent尽量占满，wrap_content随内容。改变排版不等于修改公式。

### 4.9 strings.xml：【改7】标签、单位和小数位

```xml
<string name="input1_label">Height (cm)</string>
<string name="result_format">BMI: %1$.2f</string>
```

两位小数改一位：%1$.1f；想无小数用%1$.0f，因为传入仍是double，不要直接改成%d。category_labels顺序与category返回值对应；choice_options是Spinner选项。

values默认英文、values-zh中文，资源name相同。换题时两份一起改，系统中文才不会仍出现旧标签。XML中的小于号写 `&lt;`，&写`&amp;`，换行写`\n`。

## 5. 换题的最短路线

1. 复制00-starter整个目录到自己的工作位置，Open副本；或选最像题目的现成实例。
2. FormConfig：输入数量、范围、整数、单选/下拉开关。
3. Calculator：公式、分类、额外领域条件。
4. 两份strings：App名、题目、标签、单位、结果格式、分类、说明。
5. FormConfig：改示例值。Run后点示例，核对手算答案。
6. 如题目有排版要求，改两份layout；一到三项数字输入不必重写跳转。
7. 验证空值、范围、分类边界、返回、旋转，生成最后的APK。

具体操作表：[EDIT-MAP](EDIT-MAP.md)；完整替换内容：[通用模板改BMI](STARTER-TO-BMI.md)。

## 6. 增加题目特有控件：必须接完哪些地方

### 第4项数字输入

**不能只把INPUT_COUNT改成4**，自动逻辑目前只支持1–3项。

1. activity_main.xml复制第三输入组，ID改field4Group/input4，标签改input4_label。
2. 两份strings加input4_label。
3. MainActivity声明input4，onCreate绑定。
4. submit原try内加 `double d = readNumber(input4, 0, 100, false);`，范围按题目。
5. Calculator签名增加d，并同时修改MainActivity和ResultActivity的调用。
6. ResultActivity增加EXTRA_D，主页面putExtra，结果页getDoubleExtra并加入报告。
7. 清空、示例、偏好保存/恢复按需要加上input4。

只加XML不读取，结果不会使用新输入；只改方法签名不改调用则编译失败。

### 姓名等文本

XML加EditText、inputType=textPersonName；MainActivity绑定并读getText().toString().trim()，不要parseDouble。通过putExtra("name",name)发送，结果页getStringExtra接收。只用于展示就不用改Calculator。

### Checkbox、Spinner、RadioGroup

Checkbox用isChecked()取boolean；不是比较它的text。Spinner本包已接好，SHOW_CHOICE=true，改choice_options，公式按choice分支。RadioGroup本包预设性别，需要会员/非会员等选择时改文案与业务含义，必要时重命名变量并同步key。

### 显示多个结果

均摊题若还要总金额，在ResultActivity设置详情前加：

```java
double total = a * (1 + b / 100.0);
details.append(getString(R.string.total_format, total));
```

两份strings加total_format，例如`Total: %1$.2f\n`。若要独立大字输出，在结果XML加TextView，再绑定setText。别把总额塞到“每人应付”的标签下。

### 新增页面和历史

New → Activity → Empty Views Activity（Java），或手动创建Java+XML；Manifest的application内注册。新页面用startActivity打开，只是返回则finish。

记住输入不是历史列表。若题目要求SQLite多条记录，可参考 [旧存储章（在线）](https://github.com/echo-yufan/EE5415-Android-Java-Tutorial/blob/main/docs/07-storage.md) 和仓库根目录旧app。新框架不把数据库强行接进每一道题。

## 7. 旋转、冷启动、保存分别怎么处理

旋转常导致Activity重建，onCreate再次运行。有唯一ID的EditText等可由系统恢复视图状态；报告根据Intent重算。偏好恢复只在savedInstanceState==null时做，避免用旧资料覆盖尚未提交的新输入。

SharedPreferences用于冷启动后恢复；有效提交后才写。清空删除模板saved_form偏好。若新加自定义临时结果，可用onSaveInstanceState保存；不是所有Java字段都会自动保留。

本包没有专门layout-land，横屏可滚动。明确要求横屏双栏时新建同名layout-land资源，保留相同控件ID；不要锁定竖屏来替代横屏要求。

## 8. 构建、排错和交卷

在实际打开的那套工程根目录执行：

```powershell
$env:JAVA_HOME = '你自己的JDK11目录'
.\gradlew.bat assembleDebug
```

APK在app/build/outputs/apk/debug/app-debug.apk。缓存完整后可加--offline；缺缓存就联网构建。IDE菜单通常是Build → Build Bundle(s)/APK(s) → Build APK(s)。

| 现象 | 最先检查 |
|---|---|
| Run后还是旧App | 是否Open了仓库根目录而不是exam-kit子工程 |
| SDK not found | SDK Manager、当前工程local.properties |
| JDK/Gradle不匹配 | Gradle JDK与终端JAVA_HOME分别核对 |
| No cached version | 离线缓存不全，先联网完整构建 |
| R或资源名红 | 第一条XML编译错误、资源name、误导入android.R |
| 按钮闪退 | Logcat的FATAL EXCEPTION/Caused by，找到自己的Java行号 |
| findViewById为null | setContentView及当前布局中是否有该ID |
| setText(20)异常 | int被当资源ID，改String.valueOf(20) |
| 新公式不生效 | 是否修改了另一份工程的Calculator |
| 页面打不开 | Manifest注册、类名、包名 |
| 菜单没显示 | 主题是否误改NoActionBar却没配Toolbar |
| 中文仍是旧题 | values-zh是否同步更新 |

最少验收：示例正常、空输入、0/负数/边界、未选单选、返回、清空、输入页旋转、报告旋转、安装最终APK。

源码一般包含app/src、构建配置和wrapper，不需要build/.gradle/.idea/local.properties。APK、截图和源码应来自同一次最后构建，文件名按课程要求。

## 9. 官方核对资料

框架：[Application fundamentals](https://developer.android.com/guide/components/fundamentals)。工程/模块：[Projects overview](https://developer.android.com/studio/projects)。资源目录：[App resources](https://developer.android.com/guide/topics/resources/providing-resources)。版本依据：[AGP7.3](https://developer.android.com/build/releases/agp-7-3-0-release-notes)。安装：[Android Studio install](https://developer.android.com/studio/install)。

本版实际执行的验证及未覆盖范围：[verification/RESULTS.md](verification/RESULTS.md)。
