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
