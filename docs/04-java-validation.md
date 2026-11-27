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
