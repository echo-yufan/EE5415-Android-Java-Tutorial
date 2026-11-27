# 6. 菜单、图片、中英文、横屏与状态恢复

[上一章](05-activities.md) · [下一章](07-storage.md)

## 6.1 字符串资源和多语言

默认：`res/values/strings.xml`。中文：`res/values-zh/strings.xml`。两边资源 name 相同，内容不同：

```xml
<!-- values/strings.xml -->
<string name="calculate">Calculate</string>
<!-- values-zh/strings.xml -->
<string name="calculate">计算</string>
```

XML 使用 `android:text="@string/calculate"`，Java 使用 `getString(R.string.calculate)`。设备语言为中文时会选择中文资源，否则默认资源提供回退。切换系统语言测试即可；本工程未实现 App 内语言切换按钮。

数组也可本地化。参数位置使用 `%1$s`、`%2$.2f`，翻译时可以调整语序。XML 文字中的 `<` 写成 `&lt;`，`&` 写成 `&amp;`，换行写 `\n`。数组分类顺序必须一致。

## 6.2 图片和形状

PNG/WebP 放 `res/drawable`，文件名如 `status_ok.png`；矢量图用 Vector Asset 或 XML。本例 [ic_ok.xml](../app/src/main/res/drawable/ic_ok.xml) 和 [ic_notice.xml](../app/src/main/res/drawable/ic_notice.xml) 是可缩放矢量。

```java
ImageView image = findViewById(R.id.statusIV);
image.setImageResource(category == 1 ? R.drawable.ic_ok : R.drawable.ic_notice);
image.setContentDescription(labels[category]);
```

`contentDescription` 供读屏使用；不要只靠颜色表达分类。本例用文字、图形共同表达。背景圆角可用 shape：

```xml
<!-- res/drawable/panel.xml -->
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#EEF5FF" />
    <corners android:radius="12dp" />
    <padding android:left="16dp" android:right="16dp"
        android:top="16dp" android:bottom="16dp" />
</shape>
```

再给容器设置 `android:background="@drawable/panel"`。

## 6.3 Options Menu：右上角菜单

完整 XML：[main_menu.xml](../app/src/main/res/menu/main_menu.xml)。在 Activity 中加载并处理：

```java
@Override public boolean onCreateOptionsMenu(android.view.Menu menu) {
    getMenuInflater().inflate(R.menu.main_menu, menu);
    return true;
}
@Override public boolean onOptionsItemSelected(android.view.MenuItem item) {
    if (item.getItemId() == R.id.menu_clear) {
        clearForm();
        return true;
    }
    return super.onOptionsItemSelected(item);
}
```

本项目主题自带 ActionBar，所以能显示右上角溢出菜单；如果换成 NoActionBar，必须配套工具栏或改回带 ActionBar 的主题。新版 AGP 的 R.id 可能不是编译期常量，使用 `if` 判断比 `switch/case R.id.xxx` 更容易跨版本迁移。

## 6.4 Context Menu：长按菜单

三步：

1. `onCreate` 调用 `registerForContextMenu(heightET)`。
2. 重写 `onCreateContextMenu`，inflate `R.menu.input_context`。
3. 重写 `onContextItemSelected`，点击示例项后给输入框 `setText`。

完整实现见 MainActivity。长按身高框出现“填入示例”，与普通点击按钮、右上角 Options Menu 是不同事件。

## 6.5 横竖屏

本项目采用可滚动纵向布局，两个方向都能访问完整内容。若题目明确要求横屏双栏：

1. 在 res 新建 Android Resource Directory，类型 layout，增加 Orientation = Landscape，得到 `layout-land`。
2. 创建同名 `activity_main.xml`；横屏根容器可改成 horizontal LinearLayout，左右两列宽度设 0dp、weight 为 1。
3. 两份布局保留相同业务控件 ID 和兼容类型，Java 不需要写两套。
4. 同样为报告页添加横屏布局（题目要求时）。

示意外壳，两个内部列中还需放完整控件：

```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="horizontal">
    <LinearLayout android:layout_width="0dp" android:layout_height="match_parent"
        android:layout_weight="1" android:orientation="vertical" />
    <LinearLayout android:layout_width="0dp" android:layout_height="match_parent"
        android:layout_weight="1" android:orientation="vertical" />
</LinearLayout>
```

这只是结构示意，不能替代有输入、按钮和 ID 的完整布局。不建议为了绕过重建而锁定竖屏，除非题目要求。

## 6.6 恢复状态

带唯一 ID 的 EditText/RadioGroup 等通常会由系统保存恢复。本例只在 `savedInstanceState == null` 时读取偏好设置，防止旋转时把用户尚未提交的新输入覆盖为旧资料。

TextView 里由程序生成的临时结果或自定义字段，可自己保存：

```java
private String resultText = "";
@Override protected void onSaveInstanceState(Bundle outState) {
    outState.putString("result_text", resultText);
    super.onSaveInstanceState(outState);
}
// 放在 onCreate、setContentView 之后：
// if (savedInstanceState != null) {
//     resultText = savedInstanceState.getString("result_text", "");
//     resultTV.setText(resultText);
// }
```

别把大量历史记录或 Bitmap 放入 Bundle。保存旋转状态和保存重启后的数据是不同任务，后者见下一章。
