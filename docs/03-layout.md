# 3. XML 界面、输入控件与布局

[上一章](02-project-map.md) · [下一章](04-java-validation.md)

## 3.1 怎样新建和编辑布局

`app/src/main/res` 右键 → New → Android Resource Directory → Resource type 选 layout（没有该目录时才新建）。layout 右键 → New → Layout Resource File → 输入 `activity_main`。打开文件选 Code 或 Split；考试中直接写 XML 通常更容易核对 ID。

布局文件名使用小写和下划线。XML 大小写敏感，属性使用 `android:` 前缀，根节点声明 `xmlns:android="http://schemas.android.com/apk/res/android"`。

## 3.2 最小可理解布局

下面可单独放入一个练习布局；完整 BMI 布局见 [activity_main.xml](../app/src/main/res/layout/activity_main.xml)。

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="24dp">
    <EditText
        android:id="@+id/inputET"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:inputType="numberDecimal"
        android:hint="Enter a number" />
    <Button
        android:id="@+id/calculateBtn"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Calculate" />
    <TextView
        android:id="@+id/outputTV"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:textSize="24sp" />
</LinearLayout>
```

练习片段用直接文字便于看懂；最终项目把它们放到 strings.xml，用 `@string/name` 引用，方便中英文切换。

## 3.3 必会属性

| 属性 | 意义 |
|---|---|
| `layout_width` / `layout_height` | 每个控件都需要 |
| `match_parent` | 尽量填满父容器允许的空间 |
| `wrap_content` | 按内容和最小尺寸决定大小 |
| `orientation="vertical"` | LinearLayout 从上到下排列 |
| `padding` | 控件内部留白 |
| `layout_marginTop` | 控件外部向上的间距 |
| `id="@+id/heightET"` | 创建 ID，Java 用它定位 |
| `text` / `hint` | 已显示文字 / 输入为空的提示 |
| `inputType="numberDecimal"` | 提示键盘输入小数；仍需 Java 校验 |
| `textSize="18sp"` | 字体跟随系统字体缩放 |
| `labelFor="@id/heightET"` | 把文字标签关联到输入框 |

尺寸用 dp，字体用 sp，避免到处写 px。RadioButton 要放在同一个 RadioGroup 中才能互斥；未选时 `getCheckedRadioButtonId()` 为 -1。

## 3.4 为什么外面有 ScrollView

输入项多、横屏或键盘弹出时，垂直空间变少。ScrollView 允许滚动到底部。**ScrollView 只能有一个直接子控件**，因此里面放一个 LinearLayout，再把所有输入和按钮放进它。

本例所有页面使用这一结构，即使没有单独横屏布局，也能滚动访问按钮。“横屏可用”和“有专门横屏设计”是两个要求；如果题目要求后者，见第 6 章。

## 3.5 如果题目要求 ConstraintLayout

可保留新项目自带的 ConstraintLayout 依赖和根容器。每个子控件给足水平、垂直约束，例如：

```xml
<!-- 位于 ConstraintLayout 内，根节点还要声明 xmlns:app -->
<Button
    android:id="@+id/reportBtn"
    android:layout_width="0dp"
    android:layout_height="wrap_content"
    android:text="@string/calculate"
    app:layout_constraintStart_toStartOf="parent"
    app:layout_constraintEnd_toEndOf="parent"
    app:layout_constraintTop_toBottomOf="@id/weightET" />
```

`xmlns:app="http://schemas.android.com/apk/res-auto"`。在 ConstraintLayout 里宽度 0dp 通常表示按约束伸展；在普通 LinearLayout 里不能照搬这个解释。本仓库主工程没有 ConstraintLayout 依赖，不能直接把该片段塞进现有布局运行。

小练习：给 BMI 输入页加一个 `CheckBox`“显示更多信息”，然后在点击计算时读取 `isChecked()`。先让控件和监听器正常，再决定如何影响输出。
