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
