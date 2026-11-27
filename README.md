# Android Java 上机即用包（第二版）

**新分支：exam-ready-java-kit。先下载完整源码，打开一个工程，再在固定位置改题。**

这一版按“现成框架 → 每个目录和文件的作用 → 题目变了具体改哪里”重写。五套工程都有完整 Java、XML、Manifest、Gradle wrapper 和可运行逻辑，无需先拼零散片段。

| 需求 | 直接打开的源码目录 | 独立源码 ZIP |
|---|---|---|
| 通用框架，复制后修改 | [00-starter](exam-kit/00-starter) | [00-starter.zip](exam-kit/archives/00-starter.zip) |
| 类似原作业的 BMI | [01-bmi](exam-kit/01-bmi) | [01-bmi.zip](exam-kit/archives/01-bmi.zip) |
| 单输入＋下拉框：双向温度转换 | [02-temperature](exam-kit/02-temperature) | [02-temperature.zip](exam-kit/archives/02-temperature.zip) |
| 两项成绩＋等级 | [03-grade](exam-kit/03-grade) | [03-grade.zip](exam-kit/archives/03-grade.zip) |
| 三项输入：小费和人数均摊 | [04-tip-split](exam-kit/04-tip-split) | [04-tip-split.zip](exam-kit/archives/04-tip-split.zip) |

**推荐一次下载 [五套源码＋完整新教程 ZIP](exam-kit/archives/ALL-SOURCE-AND-GUIDE.zip)。** 下载单个 ZIP/APK 时打开文件后点 **Download raw file**；也可在本分支绿色 **Code → Download ZIP** 下载所有内容。

**Android Studio → Open → 选一套工程，例如 exam-kit/01-bmi 这一层。不要选 app 子目录，也不要选仓库根目录。** 根目录保留第一版旧 BMI 供对照，第二版五套新工程全部在 exam-kit 内。

- [完整新教程：SDK、Android Java框架、每个目录和文件的作用](exam-kit/GUIDE.md)
- [考场修改地图：拿到题目后按顺序改哪里](exam-kit/EDIT-MAP.md)
- [完整实操：通用模板改成BMI，逐段给出替换内容](exam-kit/STARTER-TO-BMI.md)
- [已构建的5份APK](exam-kit/apks) · [本版验证记录](exam-kit/verification/RESULTS.md)

模板已接好：输入页 → 空值/数字/范围/整数校验 → 公式 → 分类 → 结果页 → 返回；另有清空、示例、菜单、中英文、滚动、旋转恢复及可开关的记住输入。支持1/2/3个数字输入，性别单选和方向下拉框可开关。

常规换题，首先改这三处：

```text
app/src/main/java/com/example/examkit/FormConfig.java   输入个数、范围、开关
app/src/main/java/com/example/examkit/Calculator.java   公式、分类
app/src/main/res/values/strings.xml                    标签、单位、小数位
```

源码中【改1】至【改7】与教程对应；MainActivity 按 A–F 区中文注释讲清初始化、点击、校验、保存和菜单。模板默认两数相加即可运行，不是等待补全的空工程。

已验证环境：SDK32 / JDK11 / AGP7.3.1 / Gradle7.4。BMI实例使用成人教学范围18–120岁；儿童分类及考试指定阈值须按题目修改。温度、成绩、均摊也都是独立完整源码。

如题目要SQLite历史，可参考根目录旧 app 和 [旧存储章节](docs/07-storage.md)；新模板的主流程不依赖数据库。
