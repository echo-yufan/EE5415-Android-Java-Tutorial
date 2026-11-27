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
