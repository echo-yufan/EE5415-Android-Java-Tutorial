# 拿到题目以后：修改地图

**先复制一整个现成工程，再修改副本。** 不知道选哪个时选00-starter；像BMI选01-bmi。完整背景看 [GUIDE](GUIDE.md)，逐段BMI实操看 [STARTER-TO-BMI](STARTER-TO-BMI.md)。

## 第一步：把题目填进这张表

| 要确定的事 | 填你的题目 | BMI示例 |
|---|---|---|
| 输入1是什么、单位、范围 | ______ | 身高cm，50–250 |
| 输入2是什么、单位、范围 | ______ | 体重kg，2–500 |
| 是否有输入3、要不要整数 | ______ | 年龄18–120，整数 |
| 单选？下拉选项？ | ______ | 性别单选 |
| 公式，单位是否转换 | ______ | kg/(cm/100)² |
| 分类阈值、等号归属 | ______ | <18.5、<25、<30、其余 |
| 输出几位小数、单位 | ______ | BMI保留2位 |
| 是否记住输入/存历史 | ______ | 记身高/年龄/性别，不记体重 |
| 额外页面、图片、布局 | ______ | 结果页、分类图标 |

模板演示范围不是通用考试标准，题目给了范围/阈值就用题目的。

## 第二步：按文件改，不用从头接框架

路径均相对于你**实际Open的工程**，例如 `exam-kit/01-bmi/`。

| 题目要求 | 具体文件 | 找到/修改的内容 |
|---|---|---|
| 只要1/2/3个数字 | java/.../FormConfig.java | INPUT_COUNT=1/2/3 |
| 要性别或两个选项单选 | FormConfig + strings | ASK_GENDER=true；改标签含义 |
| 要下拉选项 | FormConfig + strings | SHOW_CHOICE=true；choice_options数组 |
| 输入范围改变 | FormConfig | MIN_1/MAX_1等，端点包含 |
| 人数/年龄必须整数 | FormConfig | INTEGER_3=true等 |
| 允许负数 | FormConfig + layout | 范围允许负数；模板键盘已带numberSigned |
| 改公式 | Calculator.java | calculate方法；a/b/c按输入顺序 |
| 按下拉框用不同公式 | Calculator.java | choice==0/1分支 |
| 分类边界改变 | Calculator.java | category方法，别用已四舍五入的文字判断 |
| 改分类名称 | 两份strings.xml | category_labels与下标一一对应 |
| 不显示分类和图片 | Calculator.java | category返回-1 |
| App名、标题、标签、单位 | 两份strings.xml | app_name/form_title/input1_label等 |
| 两位小数改一位 | 两份strings.xml | result_format的%1$.2f改%1$.1f |
| 点示例填新题数据 | FormConfig.java | EXAMPLE_1/2/3 |
| 自动记住上次输入 | FormConfig.java | REMEMBER_INPUTS=true |
| 不记住第2项 | FormConfig.java | REMEMBER_SECOND_INPUT=false |
| 调整控件位置/大小 | res/layout/activity_main.xml | vertical/horizontal、padding、宽高 |
| 改报告排版 | res/layout/activity_result.xml | TextView/ImageView/按钮 |
| 改图片规则 | ResultActivity.java + drawable | setImageResource的条件和图片资源 |
| 加按钮或文字输入 | layout + MainActivity | XML的ID、onCreate绑定、监听读取 |
| 加多个结果 | ResultActivity + strings/layout | 在details追加或新增TextView |
| 传更多数据 | MainActivity + ResultActivity | putExtra与getExtra的key/类型同时改 |
| 新增页面 | 新Java、新layout、Manifest | 三处都要有 |
| 要右上角菜单项 | menu/main_menu.xml + MainActivity F区 | 新item+onOptionsItemSelected |
| 要长按菜单 | menu/context_menu.xml + F区 | registerForContextMenu及回调 |
| 要横屏双栏 | res/layout-land同名XML | 保持所有Java需要的ID和类型 |
| 要历史数据库 | 新存储类、历史页、C区保存 | 参考根目录旧BMI，不是偏好开关 |

`java/...` 在本包全名是 `app/src/main/java/com/example/examkit/`。资源是 `app/src/main/res/`。

## 第三步：记住这几个修改入口

```java
// FormConfig.java
public static final int INPUT_COUNT = 2;
public static final double MIN_1 = 0;
public static final double MAX_1 = 100;

// Calculator.java
public static double calculate(double a, double b, double c, int gender, int choice) {
    return a * 0.4 + b * 0.6;
}
```

```xml
<!-- values和values-zh都改，文字分别写相应语言 -->
<string name="input1_label">平时分（40%）</string>
<string name="input2_label">考试分（60%）</string>
<string name="result_format">总分：%1$.2f</string>
```

Formula使用double，`100.0`、`9.0/5.0`避免整数除法。多类分支用if/else或提前return。

## 第四步：只改哪些位置就能完成这些题

| 题目 | 推荐复制 | 必须核对 |
|---|---|---|
| 汇率转换 | 00-starter | a=金额、b=题给汇率；return a*b；确认乘/除方向 |
| 矩形面积 | 00-starter | 长宽下限；return a*b；面积单位 |
| 单位换算 | 02-temperature | 是否单向/双向、负数、选项、单位 |
| 平均成绩 | 03-grade | 加权还是普通平均、科目数、分界 |
| 餐费均摊 | 04-tip-split | 小费是百分数还是小数、人数正整数 |
| BMI | 01-bmi | 身高单位、年龄范围、成人/儿童分类表 |

## 第五步：改完马上跑这组检查

1. 改示例值，手算一个正常答案，再点示例→计算。
2. 清空后计算，应提示输入，不应跳转。
3. 测最小值、最大值、边界外；整数项填2.5。
4. 分类等号前后分别测，例如24.999和25。
5. 返回还是原表单，清空有效，旋转不丢输入和报告。
6. 构建最新APK并安装。不要交上一次公式的旧APK。

## 暂时不要为了换题改这些

已跑通时一般不用改：Gradle/AGP版本、settings仓库配置、wrapper、Java package、namespace、输入页跳结果页的协议、生命周期初始化顺序。需要两个副本同时安装才改applicationId。

必须认识它们的作用，但普通计算题先把变化集中在表单配置、公式和文字上。
