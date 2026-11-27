# EE5415 Android Java 上机教材：从安装到 BMI App

中文教材 + 可直接打开的 Java/XML 源码 + 考场速查。以已有 BMI 作业的常见知识点为例，练习独立完成一个输入、计算、报告类 App。

**先打开 [考场速查](docs/00-exam-cheatsheet.md)，再按章节学习。** 需要全文搜索或离线看代码，可以打开 [教材合订本（附完整核心源码）](docs/COMPLETE-TUTORIAL.md)。下载源码：GitHub 页面绿色 **Code → Download ZIP**，解压后打开含 `settings.gradle` 的这一层目录。

> 本资料于 2026-11-27 编写，用于考前学习。允许联网搜索不一定等于允许使用预先准备的源码；考试使用范围以教师规则为准。示例没有 AI 功能或 API key。

## 今晚建议路线（约 3 小时，可按剩余时间压缩）

| 时间 | 做什么 | 完成标准 |
|---|---|---|
| 0–30 分钟 | 安装/核对 SDK、打开项目、运行 | 模拟器或手机出现输入页 |
| 30–75 分钟 | 从空项目手写输入页、校验、BMI 公式 | 175 cm / 70 kg 得到 22.86 |
| 75–110 分钟 | 报告页、Intent、返回、清空 | 两页完整走通，空输入不崩溃 |
| 110–145 分钟 | 中英文、菜单、旋转恢复 | 横屏可滚动，语言与菜单正常 |
| 145–180 分钟 | 按需练习保存、数据库；计时换一道题 | 能改为温度或成绩计算器 |

时间不足，先读第 1–5 章和速查。数据库、图表、架构在题目要求时再加。

## 教材目录

1. [安装 Android Studio、SDK、JDK 与设备](docs/01-setup.md)
2. [新建 Java/XML 项目与文件地图](docs/02-project-map.md)
3. [XML 界面、输入控件与布局](docs/03-layout.md)
4. [Java、监听器、输入校验与计算](docs/04-java-validation.md)
5. [Activity、Intent、Bundle 与报告页](docs/05-activities.md)
6. [菜单、图片、中英文、横屏与状态恢复](docs/06-resources-state.md)
7. [SharedPreferences、SQLite 与历史记录](docs/07-storage.md)
8. [把 BMI 改成其他题目：完整温度计算例子](docs/08-adapt-exercises.md)
9. [报错排查、Logcat、APK 与提交](docs/09-troubleshooting.md)
10. [选学：MVP/MVVM/MVI、儿童表与趋势图](docs/10-extensions.md)
11. [验收用例与本仓库验证记录](docs/11-verification.md)
12. [官方资料入口](docs/12-official-references.md)

## 源码入口

| 文件 | 作用 |
|---|---|
| [MainActivity.java](app/src/main/java/com/example/exam/bmi/MainActivity.java) | 输入、校验、提交、菜单、保存资料 |
| [BmiCalculator.java](app/src/main/java/com/example/exam/bmi/BmiCalculator.java) | 纯 Java 公式和分类 |
| [ReportActivity.java](app/src/main/java/com/example/exam/bmi/ReportActivity.java) | 接收 Bundle、格式化报告、返回 |
| [BmiDbHelper.java](app/src/main/java/com/example/exam/bmi/BmiDbHelper.java) | 每天一条 SQLite 记录 |
| [HistoryActivity.java](app/src/main/java/com/example/exam/bmi/HistoryActivity.java) | 最近 30 个自然日的记录列表 |
| [布局](app/src/main/res/layout) / [字符串](app/src/main/res/values/strings.xml) | 可直接参考的 XML |
| [Manifest](app/src/main/AndroidManifest.xml) | Activity 注册和启动入口 |

**这是重新编写的教学简化版，不是原作业的逐文件备份。** 本例只处理 18–120 岁；性别作为资料展示，不改变成人公式。分类采用题例阈值 18.5 / 25 / 30；原作业若要求儿童表、地区标准或不同边界，请按题目替换。历史页是文本列表；图表属于第 10 章的选学内容，未集成到主项目。

## 打开和运行

本机原 BMI 环境是旧版 Android Studio / JDK 11 / AGP 7.3.1 / Gradle 7.4 / compileSdk 32。本项目沿用它便于本机复现，并不要求新电脑降级；新版 IDE 的迁移方式见第 1 章。

1. Android Studio → Open → 选择本仓库根目录。
2. SDK Manager 安装 Android 12L / API 32 平台、Build-Tools 30.0.3、Platform-Tools；运行模拟器时还需 Emulator 和一个系统镜像。
3. Gradle JDK 选择 JDK 11，等待 Sync；SDK 路径由本机 IDE 生成，`local.properties` 不上传。
4. 选设备 → Run `app`。长按身高输入框可填入示例。
5. 终端构建：Windows PowerShell 执行 ` .\gradlew.bat assembleDebug `；macOS/Linux 执行 `sh ./gradlew assembleDebug`。

APK：`app/build/outputs/apk/debug/app-debug.apk`。仓库也提供 [已构建的教学 debug APK](downloads/BMI-Java-Tutorial-debug.apk)。首次构建需要联网下载 Gradle/插件；依赖缓存齐全后可尝试 `--offline`。

只测试公式（Windows，有 JDK 即可，不需要 Android SDK）：

```powershell
.\scripts\test-model.ps1 -JavaHome 'D:\Program\Android\Android Studio\jre'
```

把示例路径换成自己的 JDK 目录。完整手动验收见 [第 11 章](docs/11-verification.md)。
