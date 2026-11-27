package com.example.examkit;

/** 【改1：表单结构和输入范围】改完直接 Run，不需要重新生成工程。 */
public final class FormConfig {
    private FormConfig() { }

    // 支持 1、2、3 个数字输入框。隐藏的输入不会被读取或校验。
    public static final int INPUT_COUNT = 2;
    public static final boolean ASK_GENDER = false;
    public static final boolean SHOW_CHOICE = false;

    // 改成 true：有效提交后记住输入，冷启动恢复；不是历史数据库。
    public static final boolean REMEMBER_INPUTS = false;
    public static final boolean REMEMBER_SECOND_INPUT = true;

    // 【改2：输入范围】上下限均包含。需要排除 0 时自行设正下限或在 Calculator 中判断。
    public static final double MIN_1 = -1000000;
    public static final double MAX_1 = 1000000;
    public static final double MIN_2 = -1000000;
    public static final double MAX_2 = 1000000;
    public static final double MIN_3 = -1000000;
    public static final double MAX_3 = 1000000;
    public static final boolean INTEGER_1 = false;
    public static final boolean INTEGER_2 = false;
    public static final boolean INTEGER_3 = false;

    // “填入示例”按钮和长按菜单用这组值；只填表，不自动提交。
    public static final String EXAMPLE_1 = "12";
    public static final String EXAMPLE_2 = "8";
    public static final String EXAMPLE_3 = "1";
}
