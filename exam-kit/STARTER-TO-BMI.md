# 实操：把现成通用框架改成BMI

如果你马上就要BMI成品，直接Open [01-bmi](01-bmi) 即可。下面是给你练习“拿模板改题”的完整替换步骤，最终结果对应已提供的BMI工程。没有要求你从零接按钮或跳转。

## 1. 复制整个工程，先跑通

把00-starter整个文件夹复制成BmiPractice，Android Studio Open这个副本。先点示例→计算，应该看到20.00；这证明SDK、构建、设备、跳转都可用。

以下路径相对于这个副本。Java目录均为：

```text
app/src/main/java/com/example/examkit/
```

只改文件夹名字不会改变手机里的App名；App名在strings.xml。保留包名也能做新题，减少同步修改风险。

## 2. 把FormConfig.java整体替换为这份

```java
package com.example.examkit;

public final class FormConfig {
    private FormConfig() { }
    // 三个输入：身高cm、体重kg、年龄。
    public static final int INPUT_COUNT = 3;
    public static final boolean ASK_GENDER = true;
    public static final boolean SHOW_CHOICE = false;
    public static final boolean REMEMBER_INPUTS = true;
    public static final boolean REMEMBER_SECOND_INPUT = false;

    public static final double MIN_1 = 50;
    public static final double MAX_1 = 250;
    public static final double MIN_2 = 2;
    public static final double MAX_2 = 500;
    public static final double MIN_3 = 18;
    public static final double MAX_3 = 120;
    public static final boolean INTEGER_1 = false;
    public static final boolean INTEGER_2 = false;
    public static final boolean INTEGER_3 = true;

    public static final String EXAMPLE_1 = "175";
    public static final String EXAMPLE_2 = "70";
    public static final String EXAMPLE_3 = "20";
}
```

**效果**：第三个输入和性别自动出现；年龄限制整数；保存身高/年龄/性别，不保存体重。无需在MainActivity重新接RadioGroup。

这些范围是本练习约束。若题目要求6–18岁儿童，则不能继续用18–120：要同时修改范围和分类逻辑/表格。

## 3. 把Calculator.java整体替换为这份

```java
package com.example.examkit;

public final class Calculator {
    private Calculator() { }

    public static double calculate(double a, double b, double c, int gender, int choice) {
        // a=身高cm，b=体重kg，c=年龄；此成人公式不受性别影响。
        if (a <= 0 || b <= 0) throw new IllegalArgumentException("positive inputs required");
        double heightM = a / 100.0;
        return b / (heightM * heightM);
    }

    public static int category(double result) {
        if (result < 18.5) return 0;
        if (result < 25) return 1;
        if (result < 30) return 2;
        return 3;
    }
}
```

**效果**：计算变为BMI；分类下标和默认category_labels数组一致。结果页自动读取分类并更新文字与图标。

175cm先除100得1.75m；70/(1.75×1.75)=22.857…，显示22.86。不要把cm直接代入，也不要写`a ^ 2`，Java的^是异或。

## 4. 修改默认英文strings.xml中这8项

位置：`app/src/main/res/values/strings.xml`。**只替换已有同名条目，不要在同文件里再新增第二份同名string。** 其余菜单/校验/数组保持模板原样。

```xml
<string name="app_name">BMI Ready</string>
<string name="form_title">BMI calculator</string>
<string name="form_description">Adult example: height, weight, age and gender.</string>
<string name="input1_label">Height (cm)</string>
<string name="input2_label">Weight (kg)</string>
<string name="input3_label">Age (years)</string>
<string name="result_format">BMI: %1$.2f</string>
<string name="result_note">Adult teaching ranges: &lt;18.5 / &lt;25 / &lt;30 / otherwise. Use the table supplied by your question.</string>
```

这里是8个条目，不是一份新的resources文件。原文件的`<resources>`根节点和其余条目要保留。

## 5. 同步修改中文strings.xml的8项

位置：`app/src/main/res/values-zh/strings.xml`。

```xml
<string name="app_name">BMI 即用工程</string>
<string name="form_title">BMI 计算器</string>
<string name="form_description">成人示例：身高、体重、年龄、性别。</string>
<string name="input1_label">身高（cm）</string>
<string name="input2_label">体重（kg）</string>
<string name="input3_label">年龄（岁）</string>
<string name="result_format">BMI：%1$.2f</string>
<string name="result_note">成人教学阈值：&lt;18.5 / &lt;25 / &lt;30 / 其余。儿童或其他分类表按题目替换。</string>
```

默认分类数组本来就是偏瘦/正常/超重/肥胖，可以沿用；题目给不同名称就同步改两份category_labels。

## 6. 这次为什么不用改MainActivity、ResultActivity和XML

模板已把三个输入、性别、校验、传参、报告和返回接好，FormConfig决定显示哪些；ResultActivity按输入数量生成详情。布局早已包含第三项，只是在通用模板里隐藏。

正常BMI改题只改**两个Java文件和两份字符串文件**。遇到特别排版、额外输入或新增页面，再修改布局/Activity。完整01-bmi另改了安装ID以便和00-starter同时安装；你自己的副本不要求并存时可以不改。

## 7. 跑这个验收表再构建

| 输入/操作 | 应有结果 |
|---|---|
| 填示例175/70/20/男 | 22.86，正常，详情含年龄/性别 |
| 200/100/20/女 | 25.00，超重 |
| 空表点计算 | 第一个输入报必填，不跳转 |
| 身高0、体重0 | 范围错误 |
| 年龄17、121、20.5 | 范围/整数错误 |
| 清空后手填三项但不选性别 | 提示选择性别 |
| 报告返回 | 回原输入页，值还在 |
| 旋转输入页和报告页 | 保留视图/结果 |
| 有效计算后关闭重开 | 身高/年龄/性别恢复，体重为空 |

最后在该工程根执行：

```powershell
.\gradlew.bat assembleDebug
```

安装包在app/build/outputs/apk/debug/app-debug.apk。**从这里改成其他题**，依然按同一顺序：配置→公式→文字→示例→验收。
