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
