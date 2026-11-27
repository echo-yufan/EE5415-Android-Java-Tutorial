# 考场速查：拿到一道计算类 App 题目以后

[回首页](../README.md)

## 先把题目翻译成 6 件事

| 问题 | BMI 例子 | 应写在哪里 |
|---|---|---|
| 输入哪些数据、单位？ | 身高 cm、体重 kg、年龄、性别 | `activity_main.xml` |
| 哪些输入无效？ | 空、格式错误、范围错误、未选性别 | `MainActivity.openReport()` |
| 计算公式是什么？ | kg / (cm / 100.0)² | `BmiCalculator.calculate()` |
| 分类边界是什么？ | <18.5、<25、<30、其余 | `category()` |
| 如何显示、是否第二页？ | 数值、分类、图片、详情 | `ReportActivity` + XML |
| 额外评分点？ | 菜单、中英文、旋转、存储、历史 | 按题目逐项加 |

## 建议实现顺序

1. 新建 **Empty Views Activity + Java**，先 Run 空项目，确认环境可用。
2. XML 放控件：每个会被 Java 操作的控件设置 `android:id="@+id/xxx"`。
3. `onCreate`：`super` → `setContentView` → `findViewById` → `setOnClickListener`。
4. 点击：读字符串 → 空值 → try/catch 解析 → 范围 → 计算 → 展示。
5. 第二页：Java 类、XML 布局、Manifest 注册三者一起完成。
6. 最后处理图片、菜单、语言、横屏、保存，跑一遍验收表再交。

## 常用代码

```java
EditText input = findViewById(R.id.heightET);
TextView output = findViewById(R.id.resultTV);
String s = input.getText().toString().trim();
if (s.isEmpty()) { input.setError("Required"); return; }
double x;
try { x = Double.parseDouble(s); }
catch (NumberFormatException e) { input.setError("Invalid number"); return; }
if (Double.isNaN(x) || Double.isInfinite(x) || x <= 0) {
    input.setError("Must be finite and positive"); return;
}
// TextView 在当前页面布局中存在时才可以这样展示。
output.setText(String.format(java.util.Locale.getDefault(), "%.2f", x));
```

```java
// 发送：MainActivity 的实例方法里
Intent intent = new Intent(this, ReportActivity.class);
intent.putExtra("result", 22.86);
startActivity(intent);

// 接收：ReportActivity 的 onCreate 内
double result = getIntent().getDoubleExtra("result", Double.NaN);
// key、类型必须一致；接收方还要校验缺失值。
findViewById(R.id.backBtn).setOnClickListener(v -> finish());
```

```xml
<!-- 放在 Manifest 的 application 内 -->
<activity android:name=".ReportActivity" android:exported="false" />
```

常用 import：`android.os.Bundle`、`android.content.Intent`、`android.widget.EditText`、`android.widget.TextView`、`android.widget.Button`、`android.widget.Toast`。Alt+Enter 自动导入；不要导入 `android.R`。

## 最容易丢分的 12 件事

- 身高忘了 cm → m；整数除法把小数截掉：用 `100.0`、`9.0 / 5.0`。
- `setText(23)` 被当作资源 ID：用 `String.valueOf(23)`。
- `EditText.toString()` 不是输入：用 `getText().toString()`。
- `findViewById` 放在 `setContentView` 前，或 ID 属于另一页面。
- 两边 Intent key 或类型不同；`putDouble` 对应 `getDouble`。
- 分支用了多个独立 if，结果被后一个覆盖；区间用 if/else 或提前 return。
- 先四舍五入再分类，24.999 显示 25.00 时分错：分类使用原始数值。
- 没有给新 Activity 注册 Manifest。
- 点击返回又 `startActivity(MainActivity)`，页面越叠越多：一般用 `finish()`。
- 横屏固定高度导致按钮跑出屏幕：用 ScrollView。
- 只在中文资源里定义字符串，默认 `values/` 漏掉，其他语言出错。
- 只截图不测试；至少测空值、正常值、0、边界、返回、旋转。

## 遇到错误先定位阶段

| 阶段 | 首先检查 |
|---|---|
| Sync 失败 | 网络、SDK 路径、Gradle/AGP/JDK 组合 |
| 编译失败 | Build 窗口第一条具体错误、XML、import、ID |
| 安装失败 | 设备 API 与 minSdk、空间、旧签名 |
| 点按钮闪退 | Logcat → `FATAL EXCEPTION` → `Caused by` → 自己的 Java 行号 |
| 结果错误 | 单位、括号、整数除法、阈值、是否重复转换 |

详细排错见 [第 9 章](09-troubleshooting.md)。
