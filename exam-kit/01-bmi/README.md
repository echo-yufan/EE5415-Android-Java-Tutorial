# BMI 完整实例：直接打开的完整工程

**打开本目录**，不是 app 子目录，也不是整个仓库。这里有自己的 settings.gradle、Gradle wrapper 和 app 模块。

## 先运行

1. Android Studio → Open → 选这个文件夹。
2. SDK Manager 安装 API 32 平台、Build-Tools 30.0.3、Platform-Tools；Gradle JDK 选 JDK 11。
3. 等 Sync，选 Android API ≥23 的设备 → Run app。
4. 点击“填入示例”→“计算”，预期：**175 cm / 70 kg / 20岁 / 男 → BMI 22.86；200/100/20 → 25.00、超重**。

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
.\gradlew.bat assembleDebug
```

APK 在 `app/build/outputs/apk/debug/app-debug.apk`。第一次需下载构建依赖，缓存完整后可加 `--offline`。
SDK 路径不随源码分发，Android Studio 会创建本机 local.properties；不要把别人的绝对路径照抄进去。
