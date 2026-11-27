# 5. Activity、Intent、Bundle 与报告页

[上一章](04-java-validation.md) · [下一章](06-resources-state.md)

## 5.1 新增页面需要三件事

1. 创建 `ReportActivity.java`，继承与你主题配套的 Activity 类。
2. 创建 `res/layout/activity_report.xml`，在新 Activity 的 onCreate 中 `setContentView`。
3. 在 `AndroidManifest.xml` 的 `<application>` 内注册 Activity。

Android Studio 的 New → Activity → Empty Views Activity 通常会代办这些事；手工创建 Java Class 时则需要自己补齐。完整实例：[ReportActivity.java](../app/src/main/java/com/example/exam/bmi/ReportActivity.java)、[报告布局](../app/src/main/res/layout/activity_report.xml)、[Manifest](../app/src/main/AndroidManifest.xml)。

## 5.2 Intent 是启动请求，Bundle 是一组带名字的数据

在 MainActivity 校验通过后：

```java
Intent intent = new Intent(MainActivity.this, ReportActivity.class);
Bundle data = new Bundle();
data.putDouble(MainActivity.EXTRA_HEIGHT, height);
data.putDouble(MainActivity.EXTRA_WEIGHT, weight);
data.putInt(MainActivity.EXTRA_AGE, age);
data.putInt(MainActivity.EXTRA_GENDER, gender);
intent.putExtras(data);
startActivity(intent);
```

这是显式 Intent，明确指定目标类。`EXTRA_HEIGHT` 等常量只是字符串 key，例如 `"height_cm"`；发送和接收共用常量，避免拼写不一致。也可直接用 `intent.putExtra(key, value)`，不必强制另建 Bundle。

| 发送 | 接收 |
|---|---|
| `putDouble(key, x)` | `getDouble(key)` |
| `putInt(key, n)` | `getInt(key)` |
| `putString(key, s)` | `getString(key)` |
| `putBoolean(key, b)` | `getBoolean(key)` |

原 BMI 作业曾用字符串传参；本教学版传解析后的 double/int。两种都能用，但不能一边发 String、另一边按 double 读取。

## 5.3 接收和缺失数据保护

```java
Bundle data = getIntent().getExtras();
if (data == null || !data.containsKey(MainActivity.EXTRA_HEIGHT)) {
    Toast.makeText(this, R.string.invalid_data, Toast.LENGTH_SHORT).show();
    finish();
    return;
}
double height = data.getDouble(MainActivity.EXTRA_HEIGHT);
```

完整源码还检查其余 key、年龄、性别和公式输入。`getDouble` 缺失时可能给默认 0，不能把“没有异常”当作“数据有效”。本例报告页设为不导出，外部 App 不能随意启动；内部调用仍应保持协议一致。

## 5.4 渲染报告

```java
double bmi = BmiCalculator.calculate(height, weight);
int category = BmiCalculator.category(bmi);
String[] labels = getResources().getStringArray(R.array.categories);
TextView resultTV = findViewById(R.id.resultTV);
resultTV.setText(getString(R.string.bmi_value, bmi));
```

分类输出采用资源数组，顺序必须与 category 的 0/1/2/3 对应。详情格式化使用参数，避免在 Java 中写死语言。图片随分类变化，见第 6 章。

## 5.5 返回使用 finish()

`startActivity` 会把新页面压到返回栈。主页面 → 报告页，点击 `finish()` 关闭报告，回到原来的主页面；它原有输入通常还在。

不要为了“返回”再新建 MainActivity，否则返回栈会变成 Main → Report → Main → Report……。题目要求“重新开始一份表单”时，再单独考虑清空和导航策略。

## 5.6 生命周期与数据的存活时间

常见流转：`onCreate → onStart → onResume`，被遮挡/离开时 `onPause → onStop`，销毁时可能 `onDestroy`。进程被系统直接终止时，不保证一定调用 onDestroy。

| 数据 | 只存在哪里是否足够？ |
|---|---|
| 临时局部变量 | 方法结束就不能靠它保存状态 |
| Activity 字段 | 实例重建后会丢失 |
| 有 ID 的 EditText 等控件 | 通常由系统保存和恢复视图状态 |
| 小型临时业务状态 | `onSaveInstanceState` Bundle |
| 重启 App 仍需保留的资料 | SharedPreferences / 数据库 |

本例报告根据 Intent 重新计算，所以旋转后仍能显示；数据库只在主页面有效提交时写入，避免报告 onCreate 因旋转再执行时重复保存。

小练习：把“只传两个输入、在报告页计算”改成“主页面计算后传 result”。要同时修改 key、接收方式和缺失校验，再测试返回与旋转。
